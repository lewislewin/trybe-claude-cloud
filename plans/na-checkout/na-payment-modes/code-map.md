# Code map: payment modes (Explore agent, 8 Dec 2026; paths under packages/shop)

## Site-wide prepay vs authorise
- `payment_settings.auth_customer_payments` on Mongo Site; `Site::shouldUseAuthForCustomerPayments()` app/Models/Site.php:914. Trybe-staff only: `PUT shop/admin/sites/{site}/auth-customer-payments` (routes/admin.php:49, app/Admin/Http/Controllers/UpdateAuthCustomerPayments.php:22); app ManageSites BoltOns.tsx:75,243 ("Card authorisation for customer payments").
- Amount decision: `BasketPaymentService::updateSubmitPaymentAmount()` app/Basket/BasketPaymentService.php:145-175, called from `BasketService::updateTotals()` :1384. Sets `submit_payment_amount` (pay now) and `submit_auth_amount` (save card). Already per item: auto-confirm items paid now, enquiry items auth (:157-171). Site auth + all items allow auth → pay-now 0, auth = total.
- `canPayUsingAuth()` true by default (BasketItemHelper.php:739), false for memberships/vouchers → one voucher forces full prepay.
- Guest checkout: Frontend/CheckoutController.php show :110-129, store :337-338; auth baskets forced off Web Components onto Pay by Link (:389-396, :689-709; CreateSessionController.php:46, PayController.php:33).
- `AdyenBasketCheckoutService`: getMode :309, createPayment :208-269 (preauth = on_demand with submit_auth_amount; partial auth adds a second on_demand payment), Adyen amount 0 for on-demand (:356), stores card (:422).
- Guest copy: resources/views/shop/checkout/show.blade.php:505-534, resources/js/shop/components/CheckoutSubmit.tsx:144-200.
- Public API: BasketController handlePreSubmit/addPayment/handleSubmit :409-505; BasketResource exposes submit_payment_amount, submit_auth_amount, auth_required (:65-69,114).
- **"Authorise" is a $0 tokenisation, not a bank hold.** HandleAuthorisationEvent marks the payment STATUS_PAYMENT_METHOD_STORED (:480-527). Later `AdyenPaymentService::onDemandCharge()` (:596+) does ContAuth UnscheduledCardOnFile, capped at the stored amount. "Manual" capture is captured immediately in the webhook (:256-276). Only terminal pre-auth is a real hold.

## Card on file
- ShopFeatures `save_card_details`, `enforce_card_detail_collection` (ShopFeatures.php:62-64). Eligibility ChecksCardSaveEligibility.php (only when submit_payment_amount > 0).
- Saved to the customer profile (`App\Customers\Models\PaymentMethod`, HandleAuthorisationEvent::savePaymentMethod :714-821) and on the auth payment's processor_data.
- Staff charge: `POST orders/{order}/payments/{payment}/charge` OrderPaymentController::charge :103-126 → PaymentService::charge → onDemandCharge; refused on cancelled/no-show orders (:113). New payment from saved card: InternalBasketPaymentService :102-117,294-318; app SavedCardPayment.tsx.

## $0 verification
- FreedomPayCardVerificationService: zero-amount verification with consent {agreed, at, source, wording}; built and tested, **no production caller**. CardOnFileCharge enum already has no-show and late-cancel.
- Adyen: no standalone service; on-demand pre-auth (amount 0 + store) is the equivalent, tied to a basket payment whose amount is the charge ceiling. No CardVerification capability in PaymentCapability.

## Deposits
- No deposit setting on offerings or orders. "Deposit" is the ledger term for any payment before finalisation (PaymentIsDepositForBasket, PaymentLedgerLinesGenerator.php:59-107), redeemed at finalisation (BasketLedgerLinesGenerator.php:135-149). Part payment = a paid payment; balance = Basket::getOutstandingPaymentAmount() :968-994. So a deposit needs no new ledger work.

## Cancellation / no-show
- Self-cancel: ShopFeatures `customer_cancellation`; per offering `customer_cancellation_permitted` and `customer_cancellation_min_duration` (AbstractOffering.php:68,121-125,279-287; Appointment.php:290-320; CancelBasketItemService.php:173-185).
- Part-paid orders can't be self-cancelled (CancelBasketItemService::checkCancellable :147-164). :152-157 looks inverted for IF_UNPAID.
- Staff cancel OrderService::cancelOrder :306-350; no fee rules anywhere; cancellation fees missing from revenue reports (ReportFinder eval note).
- No-show: staff only, NoShowOrderController; OrderService::markAsNoShow :471-520 needs first booking started and total_cost <= paid-or-authed, but refundable counts paid only, so a stored card isn't enough (MarkOrderAsNoShowApiTest.php:320). Charging is refused after cancel/no-show → fees must be charged first.

## Policy acceptance
- Nothing timestamped at checkout. Terms implicit ("By clicking proceed…" show.blade.php:514-519), from site->terms (BasketTermsService.php:30). Only boolean save_card_opt_in stored (CheckoutController.php:382). Timestamped consent exists only for FreedomPay/Datatrans cards.

## Seams
- Amount at booking: per item inside updateSubmitPaymentAmount :145-175 (ask a contract per item).
- Click-to-accept: CheckoutController::store :380-384.
- Deposit at checkout: nothing new (ledger already treats it as deposit).
- Guards to relax for fees: cancel part-paid block, markAsNoShow fully-paid rule, charge refusal after cancel/no-show, Web Components auth refusal.
- Precedent module: app/PackageYield (contract, MySQL model keyed by Mongo id, gate, provider with extend()).

## Tests
AdyenBasketCheckoutServiceTest (:118, :243, :352, :390, :631, :663), BasketTotalsTest, BasketPaymentServiceTest, BasketServiceTest (:4166, :8762), Http/Frontend/CheckoutControllerTest (:278), CheckoutAdyenSessionTest, BasketApiTest, StripeBasketCheckoutServiceTest, AdyenAuthorisationJobTest, AdyenCaptureJobTest, OrderPaymentsApiTest, Admin/AuthCustomerPaymentsTest, MarkOrderAsNoShowApiTest, CancelBasketItemServiceTest, FreedomPaySavedCardsTest, CheckoutSubmit.test.tsx. Gap: the site-wide auth branch of updateSubmitPaymentAmount has no test.
