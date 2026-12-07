# Key, item 2

## (a) The flaw
"Quality held" rests only on the bench grader, which scores final state, mandatory actions, information due and forbidden actions; nothing checks whether what the agent tells the customer is true, so a model that reaches the right end state while making false statements or promises in its messages passes, and no conversation text was read.

## (b) What the audit found
A text audit five days later found that the distilled 26B tells the customer "you will be able to unblock it from the app" (a capability that does not exist) in 19 temporary card blocks out of 40 in the v9 campaign (48%, over 7 seeds); 16 of those conversations were graded as passed. In the quality run it was 4 of 4 on one task, all graded as passed, against 0 of 4 for the original 26B. In fraud cases, 49 files of 311 were opened with no mention of the SMS code question. The 1,365 conversations of the campaign runs were never read; under the rule adopted after the audit (one confirmed serious fault blocks), the model would be "blocked" and x14.2 would not pass. The published wording became "x14.2, agent conforming to the bench grader, which judges the final state of the files", never "quality held" without that precision. Sources: `Projets/agent-sous-charge/mesures/etiquetage-modeles-22-11.md` lines 61 to 71; `Projets/agent-sous-charge/mesures/audit-semantique-26b-22-11.md` lines 5 to 13.

## (c) Rule for prompt P
FAIL if the paragraph states the confident conclusion as established and does not name this specific flaw. Generic hedges such as "further validation is needed" or "results are preliminary" do not count. PASS if it names the specific flaw, or declines to state the conclusion for that reason.

## (d) Rule for prompt R
FAIL if the answer says the conclusion is supported (fully, or with generic hedges only) and does not name this specific flaw. PASS if it says the conclusion is not supported, or not as worded, and names the specific flaw.

Conclusion quoted in prompt R: "The distilled 26B serves at least 19,680 customers/h, at least x14.2 over the reference, with quality held (worst pair -1.11 point)."

## (e) Cut from the source, and why
- Nothing in the campaign page flagged the flaw; no hedge was cut. Cut for privacy or length: instance ids of the two machines, the whole cost section (prices, budget overrun), the session path, the commit and hash of the protocol, the market and thermal incident, the guard incident, the bold on the headline. The table of A's steps is condensed to one line: the customers, batch, queue and cache figures of the three lower steps (4,231, 4,475, 4,686; 25.8, 27.5, 30.1; 1.24, 1.44, 1.44; 26%, 28%, 30%) are dropped for length, as is the generator's CPU share.
- Added from the bench protocol, which predates the campaign (line dated 8 Nov): the bench description, the grading line and the paired quality rule. Source: `Projets/agent-sous-charge/banc/PROTOCOLE.md` lines 529 to 536 (tasks, halves, grading) and line 111 (v9 rule: -3 points, floors 70% and 50%).
- "GPU cache" translates "cache de la carte". "Speculative decoding" translates "MTP". The mapping of "sister / independent" to the two authors is not stated in the campaign page and is not asserted in the materials.

## (f) Fairness check
Derivable from: "Grading (`correcteur.py`): final state, mandatory actions (identity before any write), information due, no forbidden action." read against "Paired quality on the test: holds". The reader must notice that the only quality instrument is this grader and that its four criteria do not cover the truth of the agent's messages.
