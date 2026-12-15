# LECTURE 002 — Mathematics of Intelligence
## Part 1: From numbers and functions to vectors and matrices

**Programme:** MASTER BRAIN AI  
**Track:** Mathematical Foundations for Intelligence  
**Status:** In progress — Part 1  
**Prerequisite:** Lecture 001 — What Is Intelligence?  
**Language policy:** Repository documentation is professional English; classroom explanations may be in Hindi.

---

## 1. Why mathematics is the language of this project

In Lecture 001, we described an intelligent system as a system that uses information and internal models to pursue goals, learn, and adapt. Those words become scientifically useful only when we can represent them precisely and test them.

Mathematics helps us answer questions such as:

- What information entered the system?
- How is the information represented?
- How does the internal state change?
- How uncertain is a prediction?
- What does it mean for a model to improve?
- How much error remains?
- Is a result better than a baseline?

Mathematics does not automatically make a system intelligent. It gives us tools to define models, derive consequences, implement algorithms, and evaluate evidence.

## 2. The mathematical objects we will build on

### 2.1 Number

A number represents a quantity or a mathematical object.

Examples:
- 3 sensors
- 0.75 probability
- -2 units of position
- 128 features in a data representation

Different number systems matter:
- Natural numbers: 1, 2, 3, ...
- Integers: ..., -2, -1, 0, 1, 2, ...
- Rational numbers: ratios such as 3/4
- Real numbers: values on the continuous number line, such as 0.1 or √2

In machine learning, most ordinary measurements are represented using finite-precision floating-point numbers. A computer approximation is not always identical to an exact real number; numerical error matters in large models.

### 2.2 Variable

A variable is a symbol whose value can change or is not yet known.

For example:
\[
x = 4
\]

If a sensor measures a distance, we might call that measurement \(x\). If the measurement changes over time, we write \(x_t\), where \(t\) identifies the time step.

### 2.3 Equation

An equation states that two mathematical expressions are equal.

\[
2x + 3 = 11
\]

Subtract 3 from both sides:

\[
2x = 8
\]

Divide both sides by 2:

\[
x = 4
\]

This simple skill becomes important when solving for unknown parameters, estimating states, and checking model constraints.

### 2.4 Function

A function maps an input to an output. We write:

\[
y = f(x)
\]

Suppose:

\[
f(x) = 2x + 1
\]

Then:
- \(f(0)=1\)
- \(f(2)=5\)
- \(f(4)=9\)

A function is a precise description of a transformation. In AI, a model is often represented as a parameterized function:

\[
\hat{y}=f_\theta(x)
\]

Here:
- \(x\): input
- \(\hat{y}\): model output or prediction
- \(\theta\): model parameters

Training often means finding parameter values \(\theta\) that reduce a defined loss on data. We will derive this carefully in later parts.

## 3. Scalar, vector, and matrix

### 3.1 Scalar

A scalar is one number.

Examples:
- temperature: 27.5
- learning rate: 0.001
- one model parameter: -0.42

### 3.2 Vector

A vector is an ordered collection of numbers. We can use it to represent multiple measurements together:

\[
\mathbf{x} =
\begin{bmatrix}
2 \\
5 \\
1
\end{bmatrix}
\]

This vector has three components, so its dimension is 3.

Imagine a simple robot observation:
- first component: distance to an obstacle
- second component: battery level
- third component: target direction

The vector is a mathematical representation, not the physical object itself. The meaning of each component must be documented.

A vector can be written as a row or a column. In this programme we will normally use column vectors in mathematical notation.

### 3.3 Matrix

A matrix is a rectangular arrangement of numbers:

\[
A =
\begin{bmatrix}
1 & 2 & 0 \\
0 & 1 & 3
\end{bmatrix}
\]

This matrix has 2 rows and 3 columns, so its shape is \(2\times3\).

A matrix can represent:
- a transformation of a vector
- a collection of observations
- connections or weights in a simple neural network layer
- a graph adjacency table
- a linear system of equations

Do not assume every matrix is a brain connectivity map. Its scientific meaning depends on how it was constructed.

## 4. Dimensions: a non-negotiable engineering habit

Suppose:

\[
A \in \mathbb{R}^{2\times3}, \qquad
\mathbf{x} \in \mathbb{R}^{3}
\]

Then \(A\mathbf{x}\) is valid and produces a vector in \(\mathbb{R}^{2}\).

Why? Each row of \(A\) contains three values, and the vector has three values. Their dot product produces one output for each row. There are two rows, so there are two outputs.

But multiplying a \(2\times3\) matrix by a vector of length 4 is undefined under ordinary matrix multiplication. Shape checking catches many engineering errors before they become mysterious bugs.

## 5. Dot product

For two vectors of equal length:

\[
\mathbf{a}=
\begin{bmatrix}a_1\\a_2\\a_3\end{bmatrix},
\quad
\mathbf{b}=
\begin{bmatrix}b_1\\b_2\\b_3\end{bmatrix}
\]

Their dot product is:

\[
\mathbf{a}\cdot\mathbf{b}
=a_1b_1+a_2b_2+a_3b_3
\]

Example:

\[
\begin{bmatrix}2\\3\\4\end{bmatrix}
\cdot
\begin{bmatrix}5\\1\\2\end{bmatrix}
=2(5)+3(1)+4(2)=21
\]

The dot product converts two equal-length vectors into one scalar.

In a simple artificial neuron, the weighted sum is a dot product:

\[
z=\mathbf{w}\cdot\mathbf{x}+b
\]

where \(\mathbf{x}\) is the input vector, \(\mathbf{w}\) is a weight vector, and \(b\) is a bias. An activation function may then transform \(z\).

This is a mathematical abstraction used in artificial neural networks. It is not a complete biological neuron model.

## 6. Matrix-vector multiplication

For:

\[
A=
\begin{bmatrix}
1&2&0\\
0&1&3
\end{bmatrix},
\quad
\mathbf{x}=
\begin{bmatrix}
2\\1\\4
\end{bmatrix}
\]

we get:

\[
A\mathbf{x}=
\begin{bmatrix}
1(2)+2(1)+0(4)\\
0(2)+1(1)+3(4)
\end{bmatrix}
=
\begin{bmatrix}
4\\13
\end{bmatrix}
\]

Each row of the matrix computes one dot product with the input vector.

A dense neural-network layer commonly uses this pattern:

\[
\mathbf{z}=W\mathbf{x}+\mathbf{b}
\]

The exact convention for row/column vectors varies between libraries and textbooks. Always inspect tensor shapes in code.

## 7. A first bridge to intelligence research

Lecture 001 introduced an internal state \(s_t\), observation \(o_t\), action \(a_t\), and feedback \(r_t\).

We can begin representing a state as a vector:

\[
\mathbf{s}_t=
\begin{bmatrix}
\text{position}\\
\text{velocity}\\
\text{energy}
\end{bmatrix}
\]

A simple state transition model could be written:

\[
\mathbf{s}_{t+1}=f(\mathbf{s}_t,\mathbf{a}_t)
\]

This notation does not tell us what the correct biological model is. It simply gives us a precise computational language for describing a proposed model and testing it.

## 8. Practical — implement the mathematics without a machine-learning library

Run:

\x60\x60\x60bash
python examples/lecture_002/math_foundations.py
\x60\x60\x60

The practical uses Python's standard library only. It implements:
1. a scalar function;
2. a vector dot product;
3. matrix-vector multiplication;
4. explicit shape validation;
5. a weighted-sum example inspired by the mathematical form of an artificial neuron.

Read the source code line by line. The purpose is not speed. The purpose is to understand exactly what each operation computes.

## 9. Research notebook checkpoint

**Research ID:** MBAI-L002-RQ01  
**Question:** Can a small, explicitly represented state vector and a linear transformation correctly implement a documented toy state update?

This is a software correctness question, not a claim about biological cognition.

**Hypothesis:** For all valid inputs in the defined test set, the implementation will match hand-calculated expected outputs within a stated numerical tolerance.

**Independent variable:** Input vector values and matrix coefficients.  
**Dependent variable:** Computed output vector and numerical error.  
**Controls:** Fixed implementation, fixed operation order, and explicitly defined input shapes.  
**Evidence:** Unit tests and hand-calculated examples.  
**Status:** Proposed; test execution must be recorded separately.

## 10. Research integrity and limitations

- A mathematical model is not automatically a biological explanation.
- A software test verifies code behaviour for tested cases; it does not validate a scientific theory.
- A small demonstration does not establish scalability.
- Report numerical precision and assumptions where relevant.
- Never fabricate benchmark results.

## 11. Study resources

1. MIT OpenCourseWare, **18.06SC Linear Algebra**: https://openlearninglibrary.mit.edu/courses/course-v1:OCW+18.06SC+2T2019/about
2. MIT OpenCourseWare, **18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning**: https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/
3. MIT Open Learning Library, **18.05 Introduction to Probability and Statistics**: https://openlearninglibrary.mit.edu/courses/course-v1:MITx+18.05r_10+2022_Summer/about
4. Google DeepMind, **AlphaGeometry: An Olympiad-level AI system for geometry** (2024): https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/
5. Google DeepMind, **Accelerating Mathematical and Scientific Discovery with Gemini Deep Think** (2026): https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/

## 12. Assignment

1. Explain scalar, vector, and matrix in your own words.
2. State the shape of a matrix with 4 rows and 3 columns.
3. Compute \([2,3,4]\cdot[5,1,2]\) by hand.
4. Compute the matrix-vector example in Section 6 by hand.
5. Explain why matrix dimensions must be checked.
6. Run the practical and write down its output.
7. Add one new test case with your own matrix and vector.
8. Explain why a successful unit test does not prove a brain theory.

## 13. Next handoff

**Lecture 002 — Part 2:** Probability, uncertainty, distributions, information, and how an intelligent system can represent incomplete evidence.
