# MASTER BRAIN AI — Lecture 002 Research Notebook

## Entry MBAI-L002-RQ01

**Title:** Correctness of a small vector-state transformation  
**Status:** Proposed; execution evidence not yet recorded.

### Research question
Can a small, explicitly represented state vector and a linear transformation correctly implement a documented toy state update?

### Hypothesis
For all valid inputs in the defined test set, the implementation will match hand-calculated expected outputs within a stated numerical tolerance.

### Variables
- Independent: input vector values and matrix coefficients.
- Dependent: computed output vector and numerical error.
- Controlled: implementation version, operation order, input dimensions, and numerical tolerance.

### Method
1. Select a small matrix and vector.
2. Calculate the expected result by hand.
3. Run the Python implementation.
4. Compare each output component.
5. Test invalid dimensions and confirm that the program rejects them.
6. Record Python version, command, output, and test status.

### Evidence standard
A passing unit test supports correctness for the tested cases only. It does not prove that the model represents a biological neural process.

### Results
Not yet recorded in this notebook. Update only after running the practical and tests.

### Limitations
The model uses ordinary scalar arithmetic and a linear transformation. It contains no biological neurons, synapses, learning rule, or evidence of cognition.

### Next research step
Extend the practical with a batch of vectors and compare loop-based output with a trusted numerical library in a later lesson.
