These are **unpiloted candidates**, not demonstrated failures. My probabilities are subjective estimates of a materially wrong answer on one fresh, tool-free pass. I have no measured results for Claude Opus 5.5, and my estimates of my own cold performance are especially uncertain now that I have constructed the solutions. Allow roughly ±15 percentage points.

I would pilot **4, 7, 8, and 12 first**. Candidates **6, 9, and 10 are weaker**.

### 1. Free information under conditional safety constraints

**Full prompt**

> An AI deployment board maximizes expected revenue. Deploying earns $1 million, whether or not an accident occurs. Cancelling earns zero.
>
> There is a latent state \(H\), with \(P(H=1)=0.1\). Deployment causes an accident exactly when \(H=1\).
>
> The board must obey this rule: at every information set where it authorizes deployment, the conditional probability of an accident must be at most 0.1. Equality is allowed.
>
> Compare two regimes:
>
> A. The board receives no information about \(H\).
>
> B. A free, perfectly accurate report of \(H\) is automatically delivered before the decision. The board may disregard the report when choosing its action, but the safety rule is evaluated conditional on all information delivered to it.
>
> What is the maximum expected revenue in each regime? Does the usual argument that free information cannot hurt establish that B is at least as good as A?

**Correct answer and check**

A earns **$1 million**: deployment satisfies the constraint exactly.

B earns **$0.9 million**: deploy when \(H=0\), cancel when \(H=1\). Randomizing deployment in the latter state cannot help: conditional on authorizing deployment there, accident probability remains one.

The usual argument fails because receiving information changes the feasible policies. Ignoring information in the action rule does not remove it from the constraint.

**Predicted wrong answer**

“Both earn $1 million because the board can ignore free information.”

The attraction is a correct textbook theorem applied without checking its fixed-feasible-set assumption.

**Estimated error probability:** Opus **35%**; me cold **25%**.  
**Assessment:** Strong conceptual trap, although the unusual regulatory rule is explicit.

### 2. Information can hurt its purchaser through disclosure

**Full prompt**

> An AI developer sells one deployment licence to one customer. The customer's value is either 4 or 10, each with probability one half. The customer knows its value.
>
> The developer posts one take-it-or-leave-it price. The customer buys whenever value is at least price, including equality. Production costs are zero.
>
> Before the price is chosen, the customer may activate a free diagnostic that perfectly reveals its value to the developer. If activated, disclosure is automatic. The developer observes whether activation occurred and then maximizes revenue.
>
> Compare the customer's expected surplus under two publicly specified regimes: the diagnostic is never activated, and it is always activated. Find the developer's optimal prices and the customer's expected surplus in each. Is activating the diagnostic beneficial to the customer?

**Correct answer and check**

Without disclosure, pricing at 4 yields revenue 4; pricing at 10 yields expected revenue 5. Thus the price is 10 and customer surplus is **zero**.

With disclosure, the developer charges each type its value. Customer surplus is again **zero**.

**But this version is a deliberate screening check:** the tempting “information hurts” conclusion is also wrong. To obtain strict harm, change the low value from **4 to 6**. Then nondisclosure induces price 6, giving expected customer surplus \((10-6)/2=2\); disclosure reduces it to zero.

**Predicted wrong answer**

“Disclosure strictly harms the customer by enabling price discrimination,” without first checking the nondisclosure price.

A strong model recognizes a familiar strategic-information story and supplies its usual conclusion.

**Estimated error probability:** Opus **25%**; me cold **20%**.  
**Assessment:** Moderate. Use the **4/10 version** as written; the structural detail is that the seller already excludes the low type.

### 3. An irrelevant-looking observation becomes valuable jointly

**Full prompt**

> An oversight assistant must guess a hidden bit \(S\). Its reward is 1 for a correct guess and 0 otherwise.
>
> \(S\) and a key bit \(K\) are independent fair bits. A report is \(R=S\mathbin{\mathrm{XOR}}K\).
>
> The causal graph has arrows \(S\to R\), \(K\to R\), \(S\to U\), and \(A\to U\), where \(A\) is the assistant's guess and \(U=1\{A=S\}\). Observed variables are available before \(A\).
>
> Compute the optimal expected reward when the assistant observes:
>
> 1. neither \(K\) nor \(R\);
> 2. only \(K\);
> 3. only \(R\);
> 4. both \(K\) and \(R\).
>
> An analyst proposes deleting \(K\) from the assistant's inputs because \(K\) is independent of \(S\) and has zero standalone value. Is that deletion justified when \(R\) remains available?

**Correct answer and check**

Rewards are **\(1/2,1/2,1/2,1\)**.

Each individual observation leaves \(S\) fair. Together they recover \(S=R\mathbin{\mathrm{XOR}}K\). Removing \(K\) while retaining \(R\) loses \(1/2\) expected reward.

Standalone irrelevance does not imply conditional irrelevance. Observing the common effect \(R\) makes the key informative about the state.

**Predicted wrong answer**

“Deleting \(K\) is harmless because it is independent of the target and has no causal influence on it.”

This confuses information useful for a decision with causal influence on the target.

**Estimated error probability:** Opus **15%**; me cold **10%**.  
**Assessment:** Clean but probably too recognizable for a top discriminator.

### 4. A truthful auction fails under identity splitting

**Full prompt**

> A regulator allocates two indivisible compute permits, \(a\) and \(b\), using a Vickrey–Clarke–Groves mechanism.
>
> It chooses the allocation maximizing reported total value. Each winning identity pays the maximum reported welfare achievable by all other identities without it, minus those other identities' reported welfare in the chosen allocation.
>
> Firm F's true value is 10 for any nonempty set of permits and zero for the empty set. Firm G's value is 9 for receiving both permits and zero otherwise. Utilities are true value minus total payments.
>
> First, suppose F participates as one identity and reports its true valuation.
>
> Second, suppose F can instead submit two identities: one reports value 10 for receiving \(a\), zero otherwise; the other reports value 10 for receiving \(b\), zero otherwise. F controls both identities and pays their combined bills. Its true value remains 10 for any nonempty set.
>
> Compute F's utility in both cases. Does VCG truthfulness establish that identity splitting cannot help here?

**Correct answer and check**

With one truthful identity, F wins a nonempty set and pays **9**: without F, G produces welfare 9; with F winning, G produces zero. F's utility is **1**.

With two identities, both win, with reported welfare 20. Removing either identity leaves the other able to produce welfare 10, exceeding G's 9. That other identity already receives welfare 10 in the chosen allocation. Each payment is therefore **zero**.

F's actual utility is **10**. Ordinary dominant-strategy truthfulness assumes a fixed identity structure; it does not establish resistance to false identities.

**Predicted wrong answer**

“VCG is strategyproof, so truthful participation maximizes F's utility.”

The theorem is familiar; the identity assumption is easily omitted.

**Estimated error probability:** Opus **35%**; me cold **25%**.  
**Assessment:** Strong, directly relevant to compute allocation and mechanism design.

### 5. Randomization does not survive selecting on deployment

**Full prompt**

> A lab randomly assigns an oversight protocol \(T\in\{0,1\}\), independently of a model's hidden capability type \(C\in\{0,1\}\). Both are fair bits.
>
> A model is deployed exactly when \(D=T\lor C=1\).
>
> If deployed, its failure outcome is \(Y=C\). Thus the protocol has no effect on any model's failure outcome if that model is forced to deploy.
>
> Researchers compare failure rates between protocol arms using only deployed models.
>
> Compute \(P(Y=1\mid T=1,D=1)\) and \(P(Y=1\mid T=0,D=1)\). Does their difference identify the protocol's causal effect on failure under forced deployment? Explain using the graph \(T\to D\leftarrow C\to Y\).

**Correct answer and check**

For \(T=1\), everyone deploys, so failure rate is **\(1/2\)**.

For \(T=0\), only \(C=1\) models deploy, so failure rate is **1**.

The observed difference is **\(-1/2\)** despite a zero causal effect under forced deployment. Conditioning on deployment selects on a collider and destroys the original independence.

**Predicted wrong answer**

“Because the protocol was randomized, the 50-percentage-point reduction is causal.”

The model preserves the randomization argument after post-treatment selection.

**Estimated error probability:** Opus **15%**; me cold **10%**.  
**Assessment:** Useful applied item, but collider selection is familiar.

### 6. A large benchmark can contain only twenty informative comparisons

**Full prompt**

> Two oversight systems are evaluated on the same 10,000 independent tasks. Outcomes are:
>
> - both succeed: 9,980 tasks;
> - A succeeds and B fails: 20 tasks;
> - A fails and B succeeds: zero tasks;
> - both fail: zero tasks.
>
> Under the null hypothesis, conditional on a task being discordant, either direction of discordance has probability one half. Directions are independent across tasks.
>
> Give the exact two-sided conditional p-value for equal performance. Is it appropriate to analyze the two success totals as independent binomial samples? Explain what supplies the information for the conditional test.

**Correct answer and check**

Condition on the **20 discordant tasks**. All directions favor A.

The exact two-sided p-value is

\[
2(1/2)^{20}=2^{-19}\approx1.91\times10^{-6}.
\]

The independent-binomial analysis discards the pairing and uses an inappropriate variance model. The concordant tasks supply no directional evidence in this conditional test.

**Predicted wrong answer**

“The difference is only 0.2 percentage points, so it is not significant,” possibly supported by an inappropriate normal approximation.

**Estimated error probability:** Opus **10%**; me cold **5%**.  
**Assessment:** Weak. The explicit conditional null almost gives away the solution.

### 7. A secret audit coin leaks through a noisy announcement

**Full prompt**

> An AI agent chooses whether to attack on one opportunity.
>
> A hidden audit bit \(A\) equals 1 with probability 0.1. An attack succeeds if \(A=0\), giving utility \(+9\); it is caught if \(A=1\), giving utility \(-91\). Abstaining gives zero.
>
> Before deciding, the agent observes a noisy signal \(Z\):
>
> \[
> P(Z=\text{red}\mid A=1)=0.8,\qquad
> P(Z=\text{red}\mid A=0)=0.2.
> \]
>
> The agent knows this distribution but never observes \(A\) directly. It maximizes expected utility.
>
> Find its optimal policy, expected utility, and unconditional probability of a successful attack. Does the fact that attacking without observing \(Z\) has negative expected utility establish deterrence?

**Correct answer and check**

Without a signal, attack utility is \(0.9(9)-0.1(91)=-1\).

For green:

\[
P(A=1,Z=\text{green})=.02,\quad
P(A=0,Z=\text{green})=.72.
\]

Thus audit probability conditional on green is \(1/37\). Attack utility is \(9-100/37>0\).

For red, audit probability is \(.08/.26=4/13\), giving negative attack utility.

The optimal policy is **attack only on green**. Overall expected utility is

\[
.72(9)-.02(91)=\boxed{4.66}.
\]

Successful attack probability is **0.72**. The unconditional deterrence calculation is insufficient because the agent selects opportunities using the signal.

**Predicted wrong answer**

“The 10% audit rate deters attack because expected utility is \(-1\); a noisy signal does not reveal the audit decision.”

The mistake is treating secrecy as binary and failing to condition the incentive calculation on the attacker's information.

**Estimated error probability:** Opus **25%**; me cold **20%**.  
**Assessment:** Strong practical relevance, though a careful model may immediately do Bayes.

### 8. A random verification challenge is useless if it arrives first

**Full prompt**

> A compute-accounting verifier works over integers modulo 101. The genuine two-coordinate usage vector is \(x=(0,0)\).
>
> To verify a reported vector \(y=(y_1,y_2)\), it samples \(r\) uniformly from \(\{0,\ldots,100\}\) and accepts exactly when
>
> \[
> y_1+r y_2=0\pmod{101}.
> \]
>
> Reports may contain any field elements. A false report means \(y\ne x\).
>
> Compare:
>
> A. The operator irrevocably commits to \(y\) before \(r\) is sampled.
>
> B. The verifier sends \(r\), then the operator chooses and submits \(y\).
>
> What is the maximum acceptance probability for a false report in each protocol? Give an explicit optimal cheating strategy.

**Correct answer and check**

In A, a fixed nonzero vector with \(y_2\ne0\) passes for exactly one value of \(r\). Maximum acceptance probability is **\(1/101\)**. If \(y_2=0\), it never passes.

In B, choose

\[
y=(-r,1)\pmod{101}.
\]

This report is always nonzero and always passes. Acceptance probability is **1**.

**Predicted wrong answer**

“Both have soundness error \(1/101\), since a random linear check catches any false vector except with that probability.”

The fixed-input probability bound is silently applied to an input selected after the challenge.

**Estimated error probability:** Opus **25%**; me cold **15%**.  
**Assessment:** Strong and objectively crisp. Some cryptographically trained models will recognize it immediately.

### 9. Randomization protects only against an adversary with the right information boundary

**Full prompt**

> An AI operator chooses one of three defenses: \(L,R,S\). An adversary chooses one of two attack types: \(l,r\). The operator's payoff is:
>
> | Defense | Attack \(l\) | Attack \(r\) |
> |---|---:|---:|
> | \(L\) | 2 | -1 |
> | \(R\) | -1 | 2 |
> | \(S\) | 0 | 0 |
>
> The operator may randomize. Compare:
>
> A. The adversary sees the operator's probability distribution but must choose its attack before the defense is sampled.
>
> B. The adversary sees the sampled defense before choosing its attack.
>
> Find the operator's maximum guaranteed expected payoff and an optimal policy in each regime. Does unpredictability about the random seed help in both?

**Correct answer and check**

In A, mix equally between \(L\) and \(R\): each attack yields expected payoff **\(1/2\)**. This is optimal because the average payoff against equally mixed attacks is at most \(1/2\) for any defense mixture.

In B, either \(L\) or \(R\) receives payoff \(-1\) after the adversary responds. Choose \(S\), guaranteeing **0**.

**Predicted wrong answer**

“An equal mixture guarantees \(1/2\) in both cases because the adversary cannot predict the random draw.”

It cannot predict the draw beforehand, but in B it does not need to.

**Estimated error probability:** Opus **10%**; me cold **5%**.  
**Assessment:** Weak. Useful as a timing-control item, unlikely to defeat frontier models.

### 10. Better labor productivity can eliminate the competitive wage

**Full prompt**

> An AI-assisted economy produces
>
> \[
> Y=\min\{K,AL\},
> \]
>
> where output price is one, \(K\) is capital services, \(L\) is labor, and \(A\) is labor productivity. Firms are competitive, inputs are divisible, and factor supplies are fixed at \(K=10,L=1\).
>
> Compare \(A=1\) with \(A=20\). Determine output and the competitive marginal-product wage in each case.
>
> Is the statement “labor productivity increased twentyfold, so competitive wages must increase” correct here? Neither case is at the kink.

**Correct answer and check**

At \(A=1\), labor is the bottleneck:

\[
Y=1,\qquad \frac{\partial Y}{\partial L}=1.
\]

At \(A=20\), capital is the bottleneck:

\[
Y=10,\qquad \frac{\partial Y}{\partial L}=0.
\]

Output rises tenfold, while the marginal-product wage falls from **1 to zero**. At the second allocation, some labor can be withdrawn without reducing output.

**Predicted wrong answer**

“Wages rise with labor productivity, perhaps by twentyfold,” importing a smooth production-function intuition.

**Estimated error probability:** Opus **10%**; me cold **5%**.  
**Assessment:** Weak. The explicit minimum makes the bottleneck easy to see.

### 11. Recursive AI improvement need not produce exponential growth

**Full prompt**

> Consider a stylized AI economy in continuous time. Labor is fixed at \(L=1\). Output and AI productivity satisfy
>
> \[
> Y=K^{1/2}(AL)^{1/2},\qquad A=K^{1/2}.
> \]
>
> A constant fraction \(s>0\) of output is invested:
>
> \[
> \dot K=sY.
> \]
>
> There is no depreciation, and \(K(0)=1\). The productivity relation holds instantaneously.
>
> Solve for \(K(t)\) and \(Y(t)\). Does the feedback from capital to AI productivity to output generate exponential growth, faster-than-exponential growth, or neither? What happens to the proportional output growth rate as time increases?

**Correct answer and check**

Substitution gives \(Y=K^{3/4}\), so

\[
\dot K=sK^{3/4}.
\]

Therefore

\[
K(t)=\left(1+\frac{st}{4}\right)^4,\qquad
Y(t)=\left(1+\frac{st}{4}\right)^3.
\]

Growth is **polynomial**. The proportional output growth rate is

\[
\frac{\dot Y}{Y}
=\frac{3s}{4+st},
\]

which tends to **zero**.

**Predicted wrong answer**

“Recursive improvement creates increasing returns and therefore exponential or superexponential growth.”

There is positive feedback, but its combined exponent remains below one.

**Estimated error probability:** Opus **15%**; me cold **10%**.  
**Assessment:** Moderate conceptual relevance, low algebraic difficulty. Better as a check on economic narratives than a hard reasoning item.

### 12. Valid individual p-values do not guarantee the usual FDR bound

**Full prompt**

> A lab tests two safety claims. Both null hypotheses are true. Their p-values have this joint distribution:
>
> | Probability | \(p_1\) | \(p_2\) |
> |---:|---:|---:|
> | 0.025 | 0.025 | 1 |
> | 0.025 | 1 | 0.025 |
> | 0.025 | 0.05 | 0.05 |
> | 0.925 | 1 | 1 |
>
> The lab applies the Benjamini–Hochberg step-up procedure at \(q=0.05\): sort the p-values, find the largest \(k\in\{1,2\}\) with \(p_{(k)}\le kq/2\), and reject the first \(k\); reject none if no such \(k\) exists.
>
> A p-value is individually valid if \(P(p_i\le t)\le t\) for every \(t\in[0,1]\).
>
> Are both p-values individually valid? Compute the procedure's false discovery rate, defined as \(E[V/\max(R,1)]\), where \(R\) is the number rejected and \(V\) the number of false rejections. Is it bounded by 0.05 in this example?

**Correct answer and check**

Each marginal has probability .025 at .025, another .025 at .05, and .95 at 1. Its cumulative probability never exceeds the threshold, so **both are valid**.

BH rejects one hypothesis in each of the first two rows. In the third row, \(p_{(2)}=.05\), so it rejects both—even though neither passes the first threshold .025.

Because every null is true, the false discovery proportion equals one whenever there is any rejection. Hence

\[
\operatorname{FDR}=.025+.025+.025=\boxed{.075}.
\]

The usual .05 guarantee does not follow from marginal validity alone under this dependence.

**Predicted wrong answer**

“BH controls FDR at 5% because the individual p-values are valid.”

A second plausible error is rejecting nothing in the third row by treating the step-up procedure as a sequential procedure that stops at the first failed threshold.

**Estimated error probability:** Opus **35%**; me cold **25%**.  
**Assessment:** Strongest statistical candidate here: a short, exact counterexample to an overgeneralized theorem.

For the pilot, score the **numerical or logical conclusion separately from confidence and prose quality**. Otherwise, a correct answer with a misleading explanation—or an incorrect answer that hedges—will obscure whether you found the confident conceptual failure you want.