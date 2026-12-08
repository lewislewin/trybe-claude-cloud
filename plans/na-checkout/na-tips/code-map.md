# Code map: tips (Explore agent, 8 Dec 2026; paths under packages/shop unless packages/app)

## Storage
- Tips embedded in Mongo `baskets.tips` (Basket.php:489 cast, accessor :848-857). Tip entity app/Entities/Tip.php extends OrderAdditionalAmount (id, amount, net/gross, taxes, declined, percentage, is_custom_amount, basket_item_ids, guest_id, currency). `percentage` and `is_custom_amount` are never set for tips (BasketTipService.php:37-43). amount overwritten with gross (:138).
- Per order: basket_item_ids [] and guest_id null. Per item: staff pick items in the tip modal. Per guest: only the exit gate with ask_each_guest (ExitGratuityProcessor.php:179-187, 215-239; CalculatesGratuityAmount.php).
- Tip id drives revenue lines (RevenueCalculator.php:254, 306-310), refund allocations (Basket.php:1474-1608), ES pseudo-items offering_type 'tip' (Basket.php:2329-2392). Keep the Tip on the basket; attribution data (who gets what) is tips-only → MySQL candidate.

## Entry points (all through OrderService::setTip :1150-1173 → BasketTipService::setTip :31-50, audit tip_added)
- Staff POS: PUT shop/orders/{order}/tip (OrderTipController.php:14-33), $ only, optional basket_item_ids; app TipModal.tsx:405-424 (currency input), order vs items :52-75.
- Adyen terminal: tip_on_terminal_enabled → AskGratuity (AdyenTerminalPaymentService.php:784); the reader computes % on the payment amount (post-tax, maybe partial); result → setTip(amount) order-level, no items, no guest (:691-704).
- Gantner exit gate: % only (top 4 of exit_gratuity_offering_defaults or exit_gratuity_percentages [5,10,15,20]); base = tippable items' pre-discount getTotalPrice (pre-tax in net-tax regions), per guest splits shared items by guest count (CalculatesGratuityAmount.php:20-142). Charges saved card.
- Toast gratuity: a BasketItem with revenue_centre tip, not a Tip (TenderController.php:238-283).
- Guest online checkout: none.

## Split (read time only, app/Reports/TipItems.php)
- Order-level tip: allocateTipToAllItems :421-448 splits EVENLY per item with a practitioner (allocateTo(count)), checked. Items without practitioners dropped.
- Specified items :453-486: even across listed items with practitioners.
- Within an item :491-588: packages by revenue allocation ratios; otherwise even among practitioners.
- Refund scale :593-606. Totals (:407) not scaled, rows are.
- Used by GET reports/tips and tips/queue (TipItemsController, TipListItemResource, TipBreakdownResource with allocation_method, TipItemsCsvFormatter). Only tip payout output; commissions exclude tips.

## Staff app
- TotalsCard.tsx opens TipModal; api/orders/tip.ts; PaymentRow "tip added"; refund modal.
- Report screens/Reports/reports/Tips/Tips.tsx (/reports/tips).
- Settings screens/Settings/Orders/ServiceCharge/index.tsx (terminal toggle :198-212, exit gate :220-252).

## Flags
- No tip flag in ShopFeatures; flags via Trybe\Facades\FeatureFlag::isActive($flag, $siteId). Per-site tip settings live on Mongo ServiceChargeSettings.

## Seams
- Write: OrderService::setTip / removeTip (:1150-1192) — single funnel with tip id, items, guest. No event fired; add one (TipAdded) or call a contract.
- %: CalculatesGratuityAmount (exit gate); new % field in OrderTipController.
- Read: TipItems::formatItems :201-215 → allocateTipToAllItems / allocateTipToSpecificItems: replace with a contract reading stored allocations.

## Surprises
- Split ignores value: $20 tip on $200 massage + $20 add-on pays each therapist $10.
- Per-guest tips on day passes (no practitioner) vanish from the report; report never reads guest_id; exit gate and report kept in sync by hand (CalculatesGratuityAmount.php:147-149).
- Terminal tips post-tax on whatever's charged; exit gate pre-tax on item price; receipt's tip % (Basket.php:1132-1152) is post-tax, post-discount.
- ProcessExitGratuityController accepts any integer % (negative untested).
- Toast gratuities likely missing from the Tips report.

## Tests
BasketTipServiceTest, Basket/TipRemovalTest, TipRevenueAfterRefundTest, BasketTipAmountNetTest, Unit/Entities/TipTest, Reports/TipItemsTest (no guest cases), Gantner/ExitGratuity*Test, Adyen/Terminal*Test, OrderRefundsTest, Toast TenderControllerTest; app TipModal.test.tsx, TotalsCard.test.tsx, Tips.test.tsx.
