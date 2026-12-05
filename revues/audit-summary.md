# Method audit: summary

An independent audit of the method was run with GPT-6.1 Sol (through Codex, read-only) on a draft of this folder. The full report also reviewed private application material, so it is kept private; this file lists what it found about the sample and what was changed.

| Finding | Change made |
|---|---|
| First-person claims attributed to the candidate work drafted by Claude Code | Attribution stated at the top of README.md; `tache/04-revision.md` marked as drafted by Claude Code |
| The answer key states the crux more strongly than the prompt allows | Erratum in `tache/04-revision.md`; README says independence and adaptive robustness are not established |
| "No result could change the recommendation" was too categorical | Recast as a hypothesis; disputed cases named |
| v1 model totals were 10 to 16, not 14 to 16 | Corrected |
| Group tables did not say how many answers each version graded | Counts added |
| The dissent does not reach an opposite verdict, only a different plan and timing | Described as such |
| The two large v2 disagreements were two different errors | Named separately, with quotations |
| v3's higher agreement is a fresh pass, not proof the anchor changes caused it (22 scores on unchanged criteria moved; C3 agreement 9/11 to 8/11) | Stated in README and revision history, after recomputation |
| Raw grades with scores inconsistent with an anchor | Kept unedited and flagged |
| Metadata error in the run journal (Sonnet t2 recorded as draw 1) | Amendment appended to `pilote/journal-runs.jsonl` |

The attempt to break the result that followed is in `casse-opus.md`, with its scripts and independent codings.
