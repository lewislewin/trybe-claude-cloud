# Phase 1: Explore

Goal: one brief (`00-brief.md`) that says what the source asks for, what's true today, and what
v1 could be, with every open question listed. Lewis confirms the split and the v1 candidate
before any ticket is written.

## Read the source

- PDF decks: `Read` with `pages` in ranges of at most 20 (`"1-18"`, `"19-36"`). Slides are
  images; read every one, including the appendix (sources, decision log, draft copy).
- Copy or note the source in `sources/` (a path or link, not the file if it's large).
- Pull out, per part or epic: problem, what we know (with the deck's [E]/[H]/[V] tags), outcomes,
  measures, draft MoSCoW, research questions, dependencies, the decision log and who owns it.
- Linear ids the deck cites (TRY-, ID-, PMAX-): read the ones that bear on v1 with
  `mcp__Linear__get_issue` (and `list_comments` if the answer is in the discussion).

## Map the code

Spawn one `Explore` agent per area the deck touches, in parallel, each asked a narrow question
("how is an order-level tip split across practitioners today, and where?"). Ask for file paths,
the model and route names, flags or settings that gate it, and tests that cover it. Also ask
each where the data lives (Mongo collection or MySQL table), how big and how shared it is, and
which existing classes the feature would have to hook into (the smallest set of seams). Write the
answers in the brief's "Today in the code" section with `path:line` references. Check anything
surprising yourself before it goes in.

Useful starting points in shop: `app/Basket/` (orders, totals, tips, settlement),
`app/Payments/` (Adyen, terminals, refunds), `app/Models/{Basket,BasketItem,Payment,Site}.php`,
`app/Reports/`, `app/Entities/ShopFeatures.php` (flags). Staff app screens:
`packages/app/src/screens/`. Guest shop: `packages/shop/resources/js/shop/`.

## Check against data, if it matters

A claim that decides v1's shape ("most sold-out dates have one full choice") is worth a number.
Use the `trybe-data` skill for masked production records, or the `Explore` agent on reports code.
Put the number and how you got it in the brief; it becomes evidence on a decision ticket.

## Write the brief

Fill `templates/brief.md`. The parts that matter most:

- **Split** (if the source covers several projects): name, one-line outcome, why it stands alone,
  what it depends on.
- **v1 candidate** per project: the smallest slice that moves the deck's measure, and what's
  deliberately left for later stages.
- **Open questions**, each sorted into: a decision for product or Lewis (→ decision ticket),
  an engineering fact to find out (→ answer it yourself in the code, or a question for the named
  owner), or a legal/commercial question (→ named owner, not blocking v1 unless it must).

Then stop: show Lewis the split, v1 candidates and the question list, and ask him to confirm.
