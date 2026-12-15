# Global Research Radar — Probability, Uncertainty, and Information

**Review date:** 2026-12-15  
**Programme connection:** MASTER BRAIN AI — Lecture 002, Part 2  
**Review type:** Foundational research and Google Research publication review  
**Evidence status:** Literature review; no new experimental result is claimed.

---

## 1. Foundational paper: Shannon (1948)

**Citation:** Claude E. Shannon, “A Mathematical Theory of Communication,” *The Bell System Technical Journal*, 27(3), 379–423 (July 1948), and 27(4), 623–656 (October 1948). DOI: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x

**Accessible copy:** https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf

**Core contribution:** Establishes a mathematical framework for information and communication, including entropy, coding, and communication in the presence of noise.

**Relevance to MASTER BRAIN AI:** Entropy and information measures are foundational tools for analysing uncertain observations, coding, probabilistic predictions, and information-processing systems.

**Limitations and interpretation:** Shannon entropy quantifies uncertainty in a specified probability distribution. It is not, by itself, a measure of intelligence, semantic understanding, consciousness, or biological complexity.

## 2. Google Research: probabilistic reasoning in language models

**Article:** “Evaluating and enhancing probabilistic reasoning in language models” (21 October 2024).  
**Source:** https://research.google/blog/evaluating-and-enhancing-probabilistic-reasoning-in-language-models/

**Research summary:** The Google Research team evaluated probabilistic reasoning in language models and described weaknesses in numerical probability inference. The article reports that incorporating real-world context and simplified assumptions can improve inferences about distributions.

**Relevance to MASTER BRAIN AI:** This motivates separating fluent language generation from verified numerical reasoning. Our practicals will calculate probabilities explicitly, test edge cases, and distinguish model confidence from calibrated probability.

**Caution:** The article's findings are specific to its evaluation tasks and methods. They do not establish that every language model fails every probabilistic task, nor that a model's probabilities are universally reliable.

## 3. Research questions for our programme

1. How accurately can a model estimate event probabilities under distribution shift?
2. Which calibration metrics are informative for a given task, and how sensitive are they to dataset composition?
3. How should epistemic and aleatoric uncertainty be represented and evaluated in a practical system?
4. When does adding contextual information improve probabilistic reasoning, and when can it introduce spurious assumptions?

## 4. Reproduction and evidence plan

- First reproduce elementary probability identities with deterministic unit tests.
- Next implement reliability diagrams, Brier score, log loss, and calibration error on a public, appropriately licensed dataset.
- Compare a simple baseline with a model-based method.
- Report dataset provenance, splits, metrics, confidence intervals where appropriate, and limitations.
- Do not claim reproduction of the Google study unless its task, data, methods, and evaluation are actually reproduced.

## 5. Evidence classification

- Shannon paper: published foundational research.
- Google Research article: published research summary and linked evaluation work.
- MASTER BRAIN AI practical: educational software implementation.
- MASTER BRAIN AI empirical findings: **not yet measured**.
