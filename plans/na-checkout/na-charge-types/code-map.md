# Code map: charge types (Explore agent, 8 Dec 2026; paths under packages/shop unless packages/app)

## ServiceChargeSettings
- app/Models/ServiceChargeSettings.php:44, Mongo `service_charge_settings`, per site (Site::serviceChargeSettings hasOne, Site.php:277). `getForSiteId()` (:77) creates on read.
- Fields: tip_on_terminal_enabled, tip_on_exit_gate (ask_lead_booker / ask_each_guest), tip_wording, no_tip_exit_behaviour, default_percentage, exit_gratuity_percentages, order_service_charge_percentages (quick picks, TRY-14479), offering_defaults (ServiceChargeOfferingSettings {percentage, offerings}), exit_gratuity_offering_defaults. No "enabled" field: enabled = default_percentage set or offering_defaults non-empty (ServiceChargeSettingsController.php:39,142).
- 7 readers/writers: BasketServiceChargeService:32; ServiceChargeSettingsController (only writer); OrderServiceChargePercentagesController; Gantner/ExitGratuityDeterminer:39; Gantner/CalculatesGratuityAmount:27; AdyenTerminalPaymentService:776 (tip_on_terminal_enabled); DemoSites SiteDataManifest:527. Only 2 are about the service charge; most fields are tip settings.
- Events ServiceChargeSettingsEnabled/Disabled → Vitally only.

## Calculation
- OrderAdditionalAmount (shared with Tip, TYPE_SERVICE_CHARGE / TYPE_TIP), stored as the single field Basket::service_charge (Basket.php:490): no room for several charge types.
- Pipeline UpdatesBasketTotals.php:33-70: discounts → item taxes → vouchers → updateServiceCharge (:60) → calculateTotals. total_cost += service_charge.amount + exclusive tax (:127-129).
- BasketServiceChargeService: calculateServiceCharge :97 → setItemServiceChargeAmounts :424 → updateBasketServiceChargeTotal :508 → updateServiceChargeTax :545. Staff overrides setBasketServiceCharge :38, setItemServiceCharge :48 (OrderService :1116/:1133; PUT orders/{order}/service-charge).
- Rate: getServiceChargePercentageForItem :482 (highest matching offering % wins, else default).
- Base :415-422: net (taxable amount + order discount share = after item discounts, before order discount); `site.features.apply_service_charge_to_gross` (no UI, test only) switches to gross before discounts. Order-level % path (:513-529) uses a different base.
- Tax: AdditionalAmountTaxCalculator via revenue_centres['service_charge'].tax_configuration_id; none = untaxed. Revenue centre SystemRevenueCentres::ServiceCharge. RevenueCalculator::addServiceChargeRevenue :1714 writes one order-level line.

## Not online
- UpdatesBasketTotals.php:252-261: only OrderService or a staff user (userIsAppUser) calculates it. Guest shop has no service charge or tip anywhere (CheckoutBasketAmounts.tsx:92-144 shows subtotal, taxes, total).

## Label
- No per-site rename setting. Translations only: shop `basket.service_charge` (lang/en.json:340), app `label.service_charge`. "Gratuity" already means the TIP in emails (basketsummary.blade.php:38) and printed receipts (OrderReceiptPrinter.php:540). Revenue-centre name is editable per site and used in sales rows (Basket.php:2295) but ignored by receipts.
- Label sites: ReceiptDocumentGenerator.php:412, OrderReceiptPrinter.php:320-323, fiscal (FiskalyUnified ReceiptPayloadBuilder:639, Fiskaltrust SignReceiptOperation:93 and PosV2:110), Mews BasketRevenuesToOrderItems:272, app TotalsCard.tsx:154, CheckoutOrderOverlay index.tsx:323.
- TRY-9061/8953/11494/12119/14479 not in code or git log. Exit-gate tip % choices: ExitGratuityDeterminer :150-185 (creates a Tip). Staff quick picks: order_service_charge_percentages in ServiceChargeModal.tsx.

## Reporting
- ServiceChargeItems (ES BasketItem index): per-item charge split evenly across practitioners (:201-233), 100% to practitioners, no house share anywhere. ProvisionalRevenueLines :367-398 one line; AllocationTally once per order. Commission reports exclude it. Tips allocated separately (TipItems :187-233, PractitionerItemShare). FixLegacyServiceChargeAllocations command.

## Packages and couples
- Rate looked up on the package itself, so treatment rates inside a package never apply (:491). Spread across choices by package revenue allocation weights (:272), then evenly across package items (:239-260), then evenly across practitioners in the report. Staff can only set per BasketItem. Reschedules recalc outside the staff gate (AuditsRescheduleSettlements :115-130).

## Staff app
- Settings: screens/Settings/Orders/ServiceCharge/index.tsx (default % :167, quick picks :193, exit gate :221-274). Modal: screens/OrderDetails/components/ServiceChargeModal.tsx, mounted from TotalsCard, CheckoutOrderOverlay (POS), AppointmentCalendarEventOverlay, OrderDetailsSidebar. Report: screens/Reports/reports/ServiceChargeItems.

## Seams
- Amount: getServiceChargePercentageForItem :482, getServiceChargeBaseAmount :415, UpdatesBasketTotals::updateServiceCharge :252 (online gate), updateServiceChargeTax :545. Total: calculateTotalCost :127. Revenue: addServiceChargeRevenue :1714. Label: receipts/emails/fiscal/OrderResource.php:362. Reports: BasketItem::toSearchableArray :699-743, BasketPackageItem :393-461, ServiceChargeItems::formatItems :201-233 (therapist/house split goes here), ProvisionalRevenueLines :367.
- Precedents: app/PackageYield (module), app/Models/SmsSettings.php:44 (per-site MySQL settings, getForSiteId, unique site_id).

## "Two different numbers": candidate causes
1. A charge can be added to an online order after payment: any OrderService recalculation (≈15 updateTotalCost calls), kiosk check-in (GuestCheckInWizardController:199), reschedules.
2. Staff modal vs backend use different bases and flags: modal uses auth feature `apply_service_charge_to_price` (ServiceChargeModal.tsx:166/319/399), backend `site.features.apply_service_charge_to_gross`; with neither, modal % is of total_cost (gross) while automatic defaults use net.
3. Per-item base vs order-level base differ.
4. Service charge tax left out of total_tax (UpdatesBasketTotals.php:97-102, checked) but in Basket::getTaxes (:1066); getSubtotal subtracts amount but not its exclusive tax (:891-896).
5. "Gratuity" means the tip in emails and receipts.

## Tests
BasketServiceChargeServiceTest (gross :572, couples :667-920, order discount :921), Reports/ServiceChargeItemsReportTest, Http/ServiceChargeSettingsControllerTest, OrderServiceChargePercentagesControllerTest, OrderServiceTest, BasketServiceTest (:9969, :10197), RescheduleBasketItemServiceTest (:747, :799), RevenueCalculatorTest, AdditionalAmountTaxCalculatorTest, BasketRefundServiceTest, IndexBasketItemsTest, BasketLedgerLinesGeneratorTest, room-charge tests, Gantner tests; app tests for ServiceChargeModal, TotalsCard, settings, report. No test that guest-shop orders get no service charge.
