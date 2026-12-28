# Issue tracker

Store specs and issues in local Markdown under `.scratch/<feature-slug>/`.

## Specs and issues

- Publish the spec as `spec.md` in the feature directory.
- Publish each implementation ticket as a separate `issues/<NN>-<slug>.md` file, starting at `01`. Create directories as needed.
- Record the triage label on a `Status:` line near the top of each issue. See `triage-labels.md`.
- Append comments and conversation history under `## Comments` at the end of the issue.
- To fetch a ticket, read the supplied path or look up its number in the relevant feature directory.

## Wayfinding

- Store the map in `.scratch/<effort>/map.md` with sections for Notes, Decisions so far and Fog.
- Store each question in a separate `issues/<NN>-<slug>.md` file under the effort directory, starting at `01`.
- Record the ticket type on a `Type:` line using `research`, `prototype`, `grilling` or `task`.
- List dependencies near the top using `Blocked by: NN, NN`. A ticket is unblocked when all listed tickets are resolved.
- Pick the lowest-numbered open, unblocked, unclaimed ticket. Save `Status: claimed` before starting work.
- Append the answer under `## Answer`, set `Status: resolved` and add a summary and link under `## Decisions so far` in the map.
