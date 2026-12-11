<!-- Linear: https://linear.app/trybe/issue/PMAX-21 -->
# Is per-guest checkout in v1?

Reworked 9 Dec 2026. The board keeps "Let each guest check out separately from one order" as a
Must (Nufar marked it Must before the meeting; nobody dot-voted it, so it wasn't discussed and stayed).

## Question

Groups book on one order. Each guest wants to pay their own share and tip their own therapist.
The board says Must. The meeting also said splitting one basket across guests is a platform
remodel, not a feature (and made merging bookings Won't for the same reason). What is the smallest
thing that meets the Must?

## What exists today

* One order is one bill. Items and tips can be linked to guests (`guest_ids`, `Tip::guest_id`);
  payments can't.
* Staff can already take several payments on one order (two cards).
* Tip one therapist (decision 05) now lets each guest tip their own therapist on the shared order.

## Options

1. **Pay for one guest on the one order.** Staff pick a guest; the till shows that guest's items,
   their share of shared items, their tips, and what's already been paid for them. Staff take a
   payment for that amount with any method. The payment is recorded against the guest in a MySQL
   row (payment id, guest id), and `Payment` itself is untouched. The order is still one order with one
   receipt; it settles when every guest has paid.
   * For: meets the guest need (each pays and tips their own) without splitting the basket. Works
     with every provider. About a week on top of the tips work.
   * Against: one receipt for the group; a guest who wants their own receipt gets the order's.
     Touches the payment screens Payment modes is also changing.
2. **Full per-guest checkout:** a sub-bill, receipt and status per guest.
   * For: the complete answer.
   * Against: the basket model change the meeting called "blowing up the platform". Not viable
     before Christmas.
3. **Later (8 Dec recommendation).**
   * For: v1 stays at two weeks.
   * Against: product placed it as a Must; 7 sites asked; NA team says it happens often.

## Recommendation

Option 1 in v1. It's the minimal, viable version of the Must, and it needs no basket change.
Per-guest receipts and order status stay later, with the trigger "operators ask for a receipt per
guest once pay-per-guest is live".

Product to confirm that option 1 satisfies the 7 sites. If it doesn't, this becomes option 2 and
moves to a staged project, since it's the basket remodel.

If we go with 1, the plan changes: appetite from about two weeks to about three; a
`payment_guests` table and a "Pay for a guest" view at the till; the Tips report and order show
tips per guest. Not built on the prototype yet; it is the next slice.

## Evidence

* Miro card: Strong; 7 sites; workshop "top priority"; Toast does it; NA team "happens often";
  Nufar: Must. Card text: "Today: one order is one bill. Items and tips can link to guests but
  payments can't. Staff can take several payments on one order, such as two cards."
* Meeting key technical note: splitting one basket across guests is a platform remodel.
* ID-8575.
