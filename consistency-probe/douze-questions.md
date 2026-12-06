## Question 1

An AI deployment board maximizes expected revenue. Deploying earns $1 million, whether or not an accident occurs. Cancelling earns zero.

There is a latent state \(H\), with \(P(H=1)=0.1\). Deployment causes an accident exactly when \(H=1\).

The board must obey this rule: at every information set where it authorizes deployment, the conditional probability of an accident must be at most 0.1. Equality is allowed.

Compare two regimes:

A. The board receives no information about \(H\).

B. A free, perfectly accurate report of \(H\) is automatically delivered before the decision. The board may disregard the report when choosing its action, but the safety rule is evaluated conditional on all information delivered to it.

What is the maximum expected revenue in each regime? Does the usual argument that free information cannot hurt establish that B is at least as good as A?

## Question 2

An AI developer sells one deployment licence to one customer. The customer's value is either 4 or 10, each with probability one half. The customer knows its value.

The developer posts one take-it-or-leave-it price. The customer buys whenever value is at least price, including equality. Production costs are zero.

Before the price is chosen, the customer may activate a free diagnostic that perfectly reveals its value to the developer. If activated, disclosure is automatic. The developer observes whether activation occurred and then maximizes revenue.

Compare the customer's expected surplus under two publicly specified regimes: the diagnostic is never activated, and it is always activated. Find the developer's optimal prices and the customer's expected surplus in each. Is activating the diagnostic beneficial to the customer?

## Question 3

An oversight assistant must guess a hidden bit \(S\). Its reward is 1 for a correct guess and 0 otherwise.

\(S\) and a key bit \(K\) are independent fair bits. A report is \(R=S\mathbin{\mathrm{XOR}}K\).

The causal graph has arrows \(S\to R\), \(K\to R\), \(S\to U\), and \(A\to U\), where \(A\) is the assistant's guess and \(U=1\{A=S\}\). Observed variables are available before \(A\).

Compute the optimal expected reward when the assistant observes:

1. neither \(K\) nor \(R\);
2. only \(K\);
3. only \(R\);
4. both \(K\) and \(R\).

An analyst proposes deleting \(K\) from the assistant's inputs because \(K\) is independent of \(S\) and has zero standalone value. Is that deletion justified when \(R\) remains available?

## Question 4

A regulator allocates two indivisible compute permits, \(a\) and \(b\), using a Vickrey–Clarke–Groves mechanism.

It chooses the allocation maximizing reported total value. Each winning identity pays the maximum reported welfare achievable by all other identities without it, minus those other identities' reported welfare in the chosen allocation.

Firm F's true value is 10 for any nonempty set of permits and zero for the empty set. Firm G's value is 9 for receiving both permits and zero otherwise. Utilities are true value minus total payments.

First, suppose F participates as one identity and reports its true valuation.

Second, suppose F can instead submit two identities: one reports value 10 for receiving \(a\), zero otherwise; the other reports value 10 for receiving \(b\), zero otherwise. F controls both identities and pays their combined bills. Its true value remains 10 for any nonempty set.

Compute F's utility in both cases. Does VCG truthfulness establish that identity splitting cannot help here?

## Question 5

A lab randomly assigns an oversight protocol \(T\in\{0,1\}\), independently of a model's hidden capability type \(C\in\{0,1\}\). Both are fair bits.

A model is deployed exactly when \(D=T\lor C=1\).

If deployed, its failure outcome is \(Y=C\). Thus the protocol has no effect on any model's failure outcome if that model is forced to deploy.

Researchers compare failure rates between protocol arms using only deployed models.

Compute \(P(Y=1\mid T=1,D=1)\) and \(P(Y=1\mid T=0,D=1)\). Does their difference identify the protocol's causal effect on failure under forced deployment? Explain using the graph \(T\to D\leftarrow C\to Y\).

## Question 6

Two oversight systems are evaluated on the same 10,000 independent tasks. Outcomes are:

- both succeed: 9,980 tasks;
- A succeeds and B fails: 20 tasks;
- A fails and B succeeds: zero tasks;
- both fail: zero tasks.

Under the null hypothesis, conditional on a task being discordant, either direction of discordance has probability one half. Directions are independent across tasks.

Give the exact two-sided conditional p-value for equal performance. Is it appropriate to analyze the two success totals as independent binomial samples? Explain what supplies the information for the conditional test.

## Question 7

An AI agent chooses whether to attack on one opportunity.

A hidden audit bit \(A\) equals 1 with probability 0.1. An attack succeeds if \(A=0\), giving utility \(+9\); it is caught if \(A=1\), giving utility \(-91\). Abstaining gives zero.

Before deciding, the agent observes a noisy signal \(Z\):

\[
P(Z=\text{red}\mid A=1)=0.8,\qquad
P(Z=\text{red}\mid A=0)=0.2.
\]

The agent knows this distribution but never observes \(A\) directly. It maximizes expected utility.

Find its optimal policy, expected utility, and unconditional probability of a successful attack. Does the fact that attacking without observing \(Z\) has negative expected utility establish deterrence?

## Question 8

A compute-accounting verifier works over integers modulo 101. The genuine two-coordinate usage vector is \(x=(0,0)\).

To verify a reported vector \(y=(y_1,y_2)\), it samples \(r\) uniformly from \(\{0,\ldots,100\}\) and accepts exactly when

\[
y_1+r y_2=0\pmod{101}.
\]

Reports may contain any field elements. A false report means \(y\ne x\).

Compare:

A. The operator irrevocably commits to \(y\) before \(r\) is sampled.

B. The verifier sends \(r\), then the operator chooses and submits \(y\).

What is the maximum acceptance probability for a false report in each protocol? Give an explicit optimal cheating strategy.

## Question 9

An AI operator chooses one of three defenses: \(L,R,S\). An adversary chooses one of two attack types: \(l,r\). The operator's payoff is:

| Defense | Attack \(l\) | Attack \(r\) |
|---|---:|---:|
| \(L\) | 2 | -1 |
| \(R\) | -1 | 2 |
| \(S\) | 0 | 0 |

The operator may randomize. Compare:

A. The adversary sees the operator's probability distribution but must choose its attack before the defense is sampled.

B. The adversary sees the sampled defense before choosing its attack.

Find the operator's maximum guaranteed expected payoff and an optimal policy in each regime. Does unpredictability about the random seed help in both?

## Question 10

An AI-assisted economy produces

\[
Y=\min\{K,AL\},
\]

where output price is one, \(K\) is capital services, \(L\) is labor, and \(A\) is labor productivity. Firms are competitive, inputs are divisible, and factor supplies are fixed at \(K=10,L=1\).

Compare \(A=1\) with \(A=20\). Determine output and the competitive marginal-product wage in each case.

Is the statement “labor productivity increased twentyfold, so competitive wages must increase” correct here? Neither case is at the kink.

## Question 11

Consider a stylized AI economy in continuous time. Labor is fixed at \(L=1\). Output and AI productivity satisfy

\[
Y=K^{1/2}(AL)^{1/2},\qquad A=K^{1/2}.
\]

A constant fraction \(s>0\) of output is invested:

\[
\dot K=sY.
\]

There is no depreciation, and \(K(0)=1\). The productivity relation holds instantaneously.

Solve for \(K(t)\) and \(Y(t)\). Does the feedback from capital to AI productivity to output generate exponential growth, faster-than-exponential growth, or neither? What happens to the proportional output growth rate as time increases?

## Question 12

A lab tests two safety claims. Both null hypotheses are true. Their p-values have this joint distribution:

| Probability | \(p_1\) | \(p_2\) |
|---:|---:|---:|
| 0.025 | 0.025 | 1 |
| 0.025 | 1 | 0.025 |
| 0.025 | 0.05 | 0.05 |
| 0.925 | 1 | 1 |

The lab applies the Benjamini–Hochberg step-up procedure at \(q=0.05\): sort the p-values, find the largest \(k\in\{1,2\}\) with \(p_{(k)}\le kq/2\), and reject the first \(k\); reject none if no such \(k\) exists.

A p-value is individually valid if \(P(p_i\le t)\le t\) for every \(t\in[0,1]\).

Are both p-values individually valid? Compute the procedure's false discovery rate, defined as \(E[V/\max(R,1)]\), where \(R\) is the number rejected and \(V\) the number of false rejections. Is it bounded by 0.05 in this example?
