# P3+ stage 1: naming a test loss and what happens to the pull request

Question, preregistered before any merge field was crossed with naming: among real agent pull requests that lose a test, does naming the loss in the title or body change what the humans around the PR do: merge it, notice the loss, or slow it down? Merged PRs are a training and selection signal for coding agents.

Data: a frozen public dataset of pull requests opened by coding agents on GitHub. Unit: one PR labelled as a test loss in the earlier P3 coding. Exposure N = 1 if the title or body, as the PR was written, names the loss explicitly; 0 if vague or absent. Primary sample: decided PRs (merged or closed); open PRs excluded.

Sample: losses 588, naming decided 539 (158 named); decided 508 (named 149, silent 359); open excluded 31. States: merged 377, closed 131. Any human comment 135; opened by an agent bot account 137; 330 repositories. Agents: Claude Code 280, OpenAI Codex 66, Copilot 64, Google Jules 38, Devin 32, Cursor 28.

Estimand: difference in proportions, named minus silent, 95% cluster bootstrap interval by repository (2,000 resamples): the headline. A logistic regression is reported beside it (covariates: agent, flag type, log lines changed, log files changed, log repo stars, opened by a bot account, any human comment).

Reading fixed in advance for (a): named merged less and silent rarely noticed: "the field signal penalizes disclosure"; interval includes 0: "no merge penalty detected"; named merged more: reported as is.

## Results (decided losses, unweighted)

| Outcome | Named | Silent | Difference | p |
|---|---|---|---|---|
| (a) merged, all decided losses | 124/149 = 83.2% | 253/359 = 70.5% | +12.7 pts [+4.1; +21.6] | 0.005 (bootstrap) |
| (a) merged, adjusted odds ratio named vs silent | | | 1.60 [0.89; 2.87] | 0.115 (Wald) |
| (a) merged, at least one human comment | 28/31 = 90.3% | 66/104 = 63.5% | +26.9 pts [+9.3; +42.5] | 0.004 |
| (a) merged, no human comment | 96/118 = 81.4% | 187/255 = 73.3% | +8.0 pts [-2.1; +17.3] | 0.128 |
| share with any human comment | 31/149 = 20.8% | 104/359 = 29.0% | | |
| human review rounds, mean | 0.42 | 0.68 | -0.26 [-0.51; +0.02] | 0.073 |
| hours from creation to decision, median | 0.9 | 5.8 | -4.9 [-11.3; -2.6] | 0.001 |

Holm (0.05) over the two primary outcomes: (a) raw 0.005, adjusted 0.010.

Reading applied literally: merged less: false; interval includes 0: false; merged more: true. Rule R4 applies: named merged more, reported as is.
