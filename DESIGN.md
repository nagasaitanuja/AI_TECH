# System Design

1. **Task 1 (Knowledge Brain)** stores help center articles + screenshot descriptions in `brain_data.json` and answers questions by word-overlap matching. Unknown questions are escalated to a human expert and saved back into memory.
2. **Task 2 (Inbox Agent)** classifies incoming emails, looks up answers from Task 1, drafts replies, and tracks consecutive unedited human sends (`streak`). At `20` in a row, `auto_send` turns `True`; any human edit resets `streak` to `0`.
3. **Task 3 (Meeting to Scope)** splits long transcripts into chunks, checks Task 1 to see if a feature is already built-in (`2 hrs`) or custom (`15 hrs`), compares Meeting 2 against Meeting 1 for scope creep, and outputs a proposal marked `WAITING FOR HUMAN APPROVAL`.
