# Phase 2: Decision tickets

One ticket per question that changes what gets built. They are decision records: question,
why it matters, options with for/against, a recommendation, evidence, and once answered, the
decision. Example: [PMAX-13](https://linear.app/trybe/issue/PMAX-13).

## Draft

1. From the brief's open questions, keep the ones where a different answer changes v1's scope,
   data model, guest-facing behaviour or cost. Fold small ones into a bigger ticket. Aim for 4-8.
2. Write each as `decisions/NN-<short-slug>.md` from `templates/decision-ticket.md`:
   - **Title** is the question, under ~60 characters ("Does v1 need the 3-item cap?").
   - **Why it matters**: what breaks or costs more depending on the answer, in bullets.
   - **Options**: 2-4, each with For and Against. Include the deck's own proposal as an option
     even when you recommend against it.
   - **Recommendation**: one option, why, and "If we go with N, the plan changes: ...".
   - **Evidence**: links (deck slide, tickets, data, code paths).
3. Storage questions don't get a ticket by default: data that describes a Mongo document goes on
   it. A ticket is needed only for a new MySQL table (say what it gains from relations, and how
   it avoids a write split across Mongo and MySQL) or for moving existing Mongo data (its cost
   and what it gains).
4. Show Lewis the list of titles and recommendations in chat. He may answer some on the spot.

## Publish (only when Lewis asks)

- Find the Linear project and team; ask if unclear. Check for existing tickets with
  `mcp__Linear__list_issues` (project, query) to avoid duplicates.
- Create each with `mcp__Linear__save_issue`: team, project, title, description from the draft,
  label `Decision` (create it in the team with `create_issue_label` if missing, after asking).
- Put the Linear id at the top of the draft file.

## Record the answer

When Lewis (or product) answers:

1. Add a `## Decision: <option in a few words>` section under "Why it matters": date, who
   decided, what was chosen, and what it replaces. Keep the options for the record.
2. Set the ticket Done.
3. Update everything downstream in the same go: the brief's v1, the options map (a branch
   added, dropped or re-triggered), the PRD or build spec, and the prototype if it's built.
4. If the project keeps a Decisions document, add a row: date, decision, why, who.
