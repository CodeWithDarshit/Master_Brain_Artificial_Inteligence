# MASTER BRAIN AI — Research Notebook

## Entry MBAI-L001-RQ01

**Title:** Closed-loop feedback versus a fixed action sequence in a changing 1-D target task  
**Status:** Hypothesis proposed; experiment not yet run.

### Research question
Does an agent that observes the target at each step achieve a higher success rate than a fixed open-loop action sequence when target positions vary?

### Hypothesis
An observation-based closed-loop policy will be more robust to target-position changes than a fixed sequence, under identical world, start, target, and step-budget conditions.

### Variables
- Independent: control strategy (open-loop vs closed-loop).
- Dependent: success rate, steps to target, overshoot count.
- Controlled: world bounds, start positions, target distribution, step budget.

### Baselines
1. Fixed action sequence.
2. Random action policy.
3. Closed-loop observation-based policy.

### Procedure
1. Define a reproducible set of start/target pairs.
2. Run every policy on the same pairs.
3. Record outcomes and failures.
4. Compare success rates and steps.
5. Repeat with noisy or delayed observations as a separate condition.

### Results
Not yet measured. Do not enter estimated or invented values.

### Limitations
A one-dimensional toy world is not a model of human intelligence or biological neural processing. It tests a narrow control question only.

### Next step
Implement the fixed-sequence and random baselines, then create a benchmark script with deterministic seeds.
