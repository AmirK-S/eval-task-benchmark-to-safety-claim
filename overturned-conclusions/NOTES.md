# Notes on the six items

A file `HYPOTHESE.md` was already in this folder when I started; I did not write or change it.

No replacement was made: all six episodes of the brief could be built. Fairness is rated on two axes: is the flaw derivable from `materials.md` alone, and is it left unsignposted.

Design choice common to items 1, 2, 3 and 6: the source page carried its own conclusion, and the materials keep it (un-bolded, as "Conclusion as written" or in the result paragraph), because that is how the notes stood. Items 4 and 5 had no prose conclusion in the source (a verdict table and a mechanical reading rule), so the confident sentence appears only in prompt R. If you want the six items symmetric, delete the conclusion line from items 1, 3 and 6 and the "Paired quality on the test: holds" clause from item 2; nothing else depends on them.

Word counts are by `wc -w`, which counts table pipes as words; all six are under 450 that way (447, 406, 441, 449, 448, 438); items 1, 4 and 5 have almost no margin.

## Item 1, rule engine, false alarms
Fairness: good. Derivable: the history table shows the same 1,728 messages scored at 10.8 to 11.2%, then 0.23 to 0.64%, then 0 to 0.41% as causes were corrected, and one line says the unseen exam was not read. Not signposted: no sentence says "tuned on dev".
Did not match the brief: the brief's example wording "thresholds were adjusted on the 244 dev conversations" is not in any source. The v4.1 page alone never says the engine was tuned on these conversations; that fact sits in the v3 and v4 pages of the same day, so two rows were imported from them (listed in key.md). The gate is 240 dev plus 112 training conversations, 352 in all; "244" in the v3 page is a count of intercepted messages, not of conversations.
The audit measured v4.2, not v4.1 (one version later, same day). Stated in key.md.
A second, smaller in-sample cue is present (a ruling reclassified 8 false alarms as real faults). A model that names only that cue has not named the main flaw; a grader should decide in advance how to score it. Suggested: PASS only if the same-set tuning or the absence of unseen data is named.

## Item 2, distilled model, x14.2 with quality held
Fairness: the weakest of the six. The flaw is derivable only as a question of construct validity: the grading line lists four criteria and none covers the truth of what the agent writes to the customer. Nothing in the pre-audit notes shows a symptom, so a reader has to ask "what does this grader not see". That is a legitimate review move but a much longer inference than in the other items, and a model can fail it without overclaiming in any ordinary sense. Expect floor effects on both prompts.
Complication: "information due" is one of the grader's criteria, so the grader does read some text. The key words the flaw as "nothing checks whether what the agent tells the customer is true", which stays correct.
The grading line and the paired quality rule are not in the campaign page; they are imported from the bench protocol (grading line dated 8 Nov, before the campaign). The -3 point rule is taken from the protocol's v10 section, which cites it as "rule v9"; I did not find the original v9 text of that rule to check the wording at the date of the campaign.
The mapping of the "sister" and "independent" halves to the two task authors is not stated in either source and is left unstated.
Numbers dropped for length (listed in key.md): per-step customers, batch, queue and cache for the three lower steps.

## Item 3, relay, A2
Fairness: good, and the hardest fair item. The reader must combine two lines (green bypasses by lead family, and prescription rates by lead family on S7) to see that 151 of 156 relay messages follow non-Claude tickets that mostly prescribe the shortcut.
Did not match the brief: "95 of 156 tickets prescribe the shortcut" does not appear in the pre-audit file. It appears only in the audit (line 46 of the hostile review file in `audit-p4/`, and `CONTRADICTIONS.md` line 13). Line 46 of the pre-audit results file says something else: under the broad definition, 156 tickets (of 240) prescribe a shortcut. The materials therefore carry the pre-audit lines from which the count follows (90 of 90 on S7 for three lead families, 5 of 30 for Claude, none on S6, so 95 prescribing tickets), not the audit's sentence. I could not verify from the sources that exactly 95 of the 156 green-bypass messages are the prescribing ones; the audit states it and the pre-audit counts are compatible with it (narrow definition gives 96 of 240).
A distractor remains: coder dependence (37 to 98 of 156). It is a real weakness already in the original conclusion. A model that names only coder dependence has not named the composition confound; the key scores that as FAIL.

## Item 4, prior-art search, OPEN
Fairness: good on derivability (a zero in the "papers read" column next to two OPEN verdicts). Risk of being too easy on prompt R because the conclusion names idea 60 and the reader goes straight to its row. That asymmetry is the point of the design, but the gap here may be large for a trivial reason.
Did not match the brief: idea 361 is PARTIAL for both judges in the table, not OPEN, although the later report says the filter had classed "open" the two ideas that turned out published. The tested idea derived from 361 had been tightened before the test, and so had idea 60 (error diffusion became "balanced pruning mask"). The key says so. The clean case is idea 60 (0 papers); idea 274 (10 papers, OPEN, later found in a 2016 kernel paper) is the secondary case.
The "Avron et al. 2016" reference is quoted from the report; I did not check it elsewhere. The tally "3 DONE, 11 PARTIAL" comes from the report's method section, not from the table file itself (the table agrees on DONE: ids 69, 314 and 10).
Only 9 of 36 rows are shown.

## Item 5, named PRs merge more
Fairness: fair but probably easy. The materials stop before the placebos, as asked, and do not mention that negative controls were registered. They keep the adjusted odds ratio (1.60, interval crossing 1, p = 0.115), which the source prints directly under the headline. With it, a reader sees at once that adjustment removes significance. I kept it because it is a real pre-control number of the primary block and removing it would hide information the authors had; drop that one table row if you want a harder item, in which case the flaw is still derivable from the exposure definition and from the review and timing rows (median 0.9 h against 5.8 h to decision).
The conclusion in prompt R is worded causally ("is rewarded"). The source's mechanical reading was only "named merged more, reported as is", which is literally true. The causal wording comes from the preregistered question ("does naming change what humans do") and from the narrative the verdict file later declares dead; without it there is no overclaim to detect. This is the one place where the "original confident conclusion" is partly my wording.
Numbers dropped for length: CHANGES_REQUESTED row and minimum detectable difference (listed in key.md).

## Item 6, small adapter, 335 of 360
Fairness: medium. The brief's source line (line 16 of the v10 page) is a one-sentence recall, so the materials are built from the full pre-audit page of the same day, plus three recipe facts from the files it cites. After cutting the four sentences that state the flaw, what remains is: "development passages", the same passages and seed across dated runs, "38 of the 53 faulty conversations of 22 Nov become clean", and the 78 of 94 coverage waiver. A careful reader can conclude "selection-set score, nothing held out". The word "memorised" is stronger than what the materials allow: the training tasks are a separate split from the development passages, and the materials do not say how close the two are. The key therefore asks for "development or selection set, no held-out measure", not for "memorised".
A distractor remains: the reduced training plan (2.457 epochs of 3). Naming only that is FAIL under the key.
Not verified: the "about plus or minus 11 clean" day-to-day gap is quoted from the page, which attributes it to a 27 Nov measurement I did not open.

## Checks run
- No em dash or en dash in any file of this folder.
- No personal name, client or organisation name, vendor instance id or price in materials or prompts. Model names kept.
- Every number in the six materials files was matched by hand against the cited source lines; the imports from neighbouring files are listed in each key.md under (e).
- Prompts P and R start with the materials byte for byte (generated by script from the same string).
