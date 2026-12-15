# LECTURE 002 — Mathematics of Intelligence
## Part 2: Probability, Uncertainty, and Information Theory

**Programme:** MASTER BRAIN AI  
**Track:** Mathematical Foundations for Intelligence  
**Status:** Part 2 published; Part 3 pending  
**Prerequisite:** Lecture 002, Part 1 — numbers, functions, vectors, and matrices

---

## 1. Why probability matters in intelligent systems

Real systems rarely receive perfect information. A camera may be blurred, a sensor may be noisy, a dataset may be incomplete, and a model may encounter examples unlike those in its training set.

Probability gives us a formal language for uncertainty. It does not make uncertain information certain. It lets us state assumptions, quantify uncertainty, update beliefs when evidence arrives, and evaluate probabilistic predictions.

A probability is always interpreted relative to a model, a population or experiment, and assumptions. A model's confidence score is not automatically a calibrated probability.

## 2. Probability basics

For an event A:

\[
0 \leq P(A) \leq 1
\]

- P(A) = 0: impossible under the model.
- P(A) = 1: certain under the model.
- Values between 0 and 1 represent degrees of probability.

For a fair coin:

\[
P(\text{Heads})=\frac12, \qquad P(\text{Tails})=\frac12
\]

The probabilities of all mutually exclusive outcomes that cover the sample space sum to one.

### 2.1 Experiment, outcome, and sample space

An experiment is a process with an uncertain result. An outcome is one possible result. The sample space is the set of all possible outcomes.

For a fair six-sided die:

\[
S=\{1,2,3,4,5,6\}
\]

If A is the event “an even number appears,” then A = {2, 4, 6}, and:

\[
P(A)=\frac{3}{6}=\frac12
\]

### 2.2 Complement rule

\[
P(A^c)=1-P(A)
\]

The complement A^c means that A does not occur.

### 2.3 Addition rule

\[
P(A\cup B)=P(A)+P(B)-P(A\cap B)
\]

If A and B are mutually exclusive, their intersection has probability zero, so the final term disappears.

### 2.4 Multiplication rule

\[
P(A\cap B)=P(A)P(B\mid A)
\]

This identity connects joint probability to conditional probability.

## 3. Conditional probability

Conditional probability asks for the probability of A when B is already known to have occurred:

\[
P(A\mid B)=\frac{P(A\cap B)}{P(B)}, \qquad P(B)>0
\]

Example: in a hypothetical group of 100 people, 40 exercise regularly and 20 both exercise regularly and know how to swim.

Let A = “knows how to swim” and B = “exercises regularly.”

\[
P(A\mid B)=\frac{20}{40}=0.5
\]

This is a statement about the hypothetical group, not a general population fact.

Do not confuse P(A|B) with P(B|A). They answer different questions.

## 4. Bayes' theorem

Bayes' theorem updates a probability using evidence:

\[
P(H\mid E)=\frac{P(E\mid H)P(H)}{P(E)}
\]

where:
- H: hypothesis;
- E: observed evidence;
- P(H): prior probability;
- P(E|H): likelihood;
- P(H|E): posterior probability.

### Worked example: a hypothetical sensor

Assume:
- prior probability that an object is hot: P(H) = 0.10;
- probability of a positive sensor result when it is hot: P(+|H) = 0.90;
- probability of a false positive when it is not hot: P(+|not H) = 0.20.

First calculate the total probability of a positive result:

\[
P(+)=P(+\mid H)P(H)+P(+\mid \neg H)P(\neg H)
\]

\[
P(+)=0.90(0.10)+0.20(0.90)=0.27
\]

Then:

\[
P(H\mid +)=\frac{0.90(0.10)}{0.27}=0.3333
\]

The posterior is approximately 33.33%, not 90%. The 90% value is the sensitivity-like conditional probability P(+|H), not the probability that the object is hot after a positive result.

This illustrates the base-rate effect. Real medical or safety decisions require validated test characteristics, relevant populations, and qualified interpretation; this toy example is not a diagnostic tool.

## 5. Random variables and distributions

A random variable maps outcomes of an experiment to numerical values.

For a die roll, X can take values {1, 2, 3, 4, 5, 6}.

- **Discrete random variable:** takes countable values, such as a die result.
- **Continuous random variable:** takes values over a continuous range, such as a measured temperature.

A probability distribution describes how probability is assigned to possible values.

For a discrete random variable:

\[
\sum_x P(X=x)=1
\]

For continuous variables, probability is described by a probability density function. The probability of an interval is the integral of the density over that interval; the density value itself is not generally a point probability.

### 5.1 Expected value

The expected value is the probability-weighted average:

\[
E[X]=\sum_x xP(X=x)
\]

For a fair six-sided die:

\[
E[X]=\frac{1+2+3+4+5+6}{6}=3.5
\]

This does not mean a die can show 3.5. It is the long-run average over repeated independent fair rolls.

For a continuous variable:

\[
E[X]=\int_{-\infty}^{\infty} x f_X(x)\,dx
\]

when the expectation exists.

### 5.2 Variance and standard deviation

Variance measures squared spread around the mean:

\[
\operatorname{Var}(X)=E[(X-E[X])^2]
\]

An equivalent identity is:

\[
\operatorname{Var}(X)=E[X^2]-(E[X])^2
\]

Standard deviation is the square root of variance:

\[
\sigma_X=\sqrt{\operatorname{Var}(X)}
\]

Variance is expressed in squared units; standard deviation is expressed in the original units.

## 6. Independence

Events A and B are independent if learning that one occurred does not change the probability of the other:

\[
P(A\cap B)=P(A)P(B)
\]

Equivalently, when P(B)>0, P(A|B)=P(A).

Independence is an assumption that must be justified. Two measurements from the same person, sensor, machine, or time series may be correlated. Treating dependent data as independent can produce misleading uncertainty estimates.

## 7. Information theory

Probability describes uncertainty about outcomes. Information theory studies the mathematical representation, transmission, and limits of information.

Claude E. Shannon's 1948 paper, *A Mathematical Theory of Communication*, established a foundational mathematical framework for information and communication, including the effect of noise in communication channels.

### 7.1 Self-information

The information associated with an event of probability p is:

\[
I(x)=-\log_2 p(x)
\]

For an event with probability 1/2:

\[
I(x)=-\log_2(1/2)=1 \text{ bit}
\]

For an event with probability 1/8:

\[
I(x)=-\log_2(1/8)=3 \text{ bits}
\]

A less likely event carries more self-information when it occurs, under this definition.

### 7.2 Shannon entropy

Entropy is the expected self-information of a discrete distribution:

\[
H(X)=-\sum_x p(x)\log_2 p(x)
\]

Terms with p(x)=0 are treated as contributing zero by continuity.

For a fair coin:

\[
H(X)=-\frac12\log_2\frac12-\frac12\log_2\frac12=1 \text{ bit}
\]

For a coin that always returns heads:

\[
H(X)=-1\log_2(1)=0
\]

The first distribution is maximally uncertain between its two outcomes. The second has no uncertainty under the stated model.

Entropy is not identical to semantic meaning, intelligence, consciousness, or the total value of information.

## 8. Cross-entropy and model predictions

Suppose the true target distribution is p and a model predicts q. Cross-entropy is:

\[
H(p,q)=-\sum_x p(x)\log q(x)
\]

When the target is a single correct class, the expression reduces to the negative logarithm of the model's probability assigned to that class.

This is the basis of the common cross-entropy loss used in classification. The logarithm base changes the units and scale; machine-learning libraries commonly use natural logarithms.

A model can achieve low average loss and still be poorly calibrated in a subgroup or fail under distribution shift. Evaluation needs multiple metrics and appropriate held-out data.

## 9. KL divergence

Kullback–Leibler divergence measures how one probability distribution differs from another:

\[
D_{KL}(p\parallel q)=\sum_x p(x)\log\frac{p(x)}{q(x)}
\]

It is non-negative when defined, but it is not symmetric:

\[
D_{KL}(p\parallel q)\neq D_{KL}(q\parallel p)
\]

It is not a metric distance. If q assigns zero probability to an event that has positive probability under p, the divergence is infinite.

KL divergence appears in variational inference, distribution comparison, and many machine-learning objectives.

## 10. Mutual information

Mutual information measures how much knowing one random variable reduces uncertainty about another:

\[
I(X;Y)=\sum_{x,y}p(x,y)\log\frac{p(x,y)}{p(x)p(y)}
\]

It is zero when X and Y are independent (under the usual discrete formulation). It is useful in feature analysis and representation learning, but a high association does not establish causation.

## 11. Calibration and uncertainty in AI

A probabilistic classifier is calibrated when, across predictions assigned probability near 0.8, the event occurs approximately 80% of the time, under the evaluated data distribution and protocol.

Calibration is different from accuracy:
- Accuracy asks how often the selected class is correct.
- Calibration asks whether predicted probabilities correspond to observed frequencies.
- Sharpness asks whether predictions are concentrated rather than vague, while still being calibrated.

Useful evaluation tools include reliability diagrams, Brier score, log loss, and expected calibration error. Each has limitations; for example, expected calibration error depends on binning choices.

A model can be confidently wrong. Uncertainty estimates should be tested under distribution shift and on relevant subgroups.

## 12. Practical: probability and entropy in Python

Run from the repository root:

\x60\x60\x60bash
python examples/lecture_002/probability_information.py
python -m unittest discover -s tests -p "test_lecture_002_probability.py" -v
\x60\x60\x60

The standard-library practical computes:
1. a conditional probability;
2. a Bayes posterior for the hypothetical sensor;
3. expected value and variance for a fair die;
4. entropy for fair and biased coin distributions;
5. cross-entropy and KL divergence for small discrete distributions.

It is a deterministic arithmetic exercise. It does not train a model or validate a sensor.

## 13. Research notebook checkpoint

**Research ID:** MBAI-L002-RQ02  
**Question:** Can the probability and information-theory functions in the teaching implementation reproduce hand-calculated values and satisfy basic mathematical properties on a defined test set?

**Hypothesis:** The implementation will reproduce reference values within a declared numerical tolerance, reject invalid distributions, and return non-negative entropy and KL divergence for valid finite distributions.

**Independent variables:** Probability vectors and event probabilities supplied to each function.  
**Dependent variables:** Computed posterior, expectation, variance, entropy, cross-entropy, and KL divergence.  
**Controls:** Fixed inputs, deterministic arithmetic, fixed logarithm base, and declared tolerance.

**Evidence:** Unit tests, hand calculations, Python version, exact command, and captured output.

**Status:** Proposed. Test results must be recorded after execution; no empirical result is claimed here.

## 14. Limitations and research integrity

- A probability is meaningful only relative to assumptions and a defined reference process.
- A model score is not automatically a calibrated probability.
- Entropy measures uncertainty in a specified distribution, not intelligence or meaning.
- Statistical association is not causation.
- Synthetic examples do not establish performance on real sensors, patients, or biological systems.
- No medical diagnosis or real-world safety decision should be made from this teaching practical.

## 15. Primary and authoritative study resources

1. Claude E. Shannon, *A Mathematical Theory of Communication* (1948), Bell System Technical Journal. DOI: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x. Open copy: https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf
2. MIT OpenCourseWare, *Information and Entropy*: https://ocw.mit.edu/courses/6-050j-information-and-entropy-spring-2008/
3. MIT, *Introduction to Probability*: https://ocw.mit.edu/courses/res-6-012-introduction-to-probability-spring-2018/
4. Stanford Encyclopedia of Philosophy, *Bayes' Theorem*: https://plato.stanford.edu/entries/bayes-theorem/

## 16. Assignment

1. Explain prior, likelihood, evidence, and posterior in your own words.
2. Calculate the posterior in Section 4 by hand.
3. Explain why P(A|B) and P(B|A) are different.
4. Calculate the expected value of a fair four-sided die numbered 1 to 4.
5. Explain the difference between variance and standard deviation.
6. Calculate the entropy of a fair coin and a coin that always returns heads.
7. Explain why a model's 90% confidence score does not guarantee 90% real-world accuracy.
8. Run the practical and record the output.
9. Add one test case for a valid probability distribution and one invalid distribution.
10. Explain why Shannon entropy is not a measure of consciousness.

## 17. Next handoff

**Lecture 002 — Part 3:** Calculus, derivatives, gradients, optimization, and the mathematical foundations of learning.

We will connect these ideas to loss functions, parameter updates, and neural-network training.
