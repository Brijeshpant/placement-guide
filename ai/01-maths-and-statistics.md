# 1. Maths and statistics for AI

[All AI pages](README.md) | [Next](02-core-machine-learning.md)

**In short:** you need a small set of ideas, understood well: vectors, probability, spread, and how a model learns by going downhill.

**Think of it like this.** You can drive without building an engine, but you must know what the dials mean.

## Vectors and similarity

A vector is a list of numbers. A photo, a sentence or a student can each become one. The **dot product** multiplies matching positions and adds them up.

```python
import numpy as np

def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

cricket = np.array([0.9, 0.1, 0.0])
football = np.array([0.8, 0.2, 0.1])
cooking = np.array([0.0, 0.1, 0.9])
print(round(float(cosine(cricket, football)), 2), round(float(cosine(cricket, cooking)), 2))

X = np.ones((5, 3))              # 5 examples, 3 features each
W = np.ones((3, 2))              # turns 3 features into 2 outputs
print((X @ W).shape)             # inner sizes must match: (5,3) x (3,2)
```

Output:

```text
0.98 0.01
(5, 2)
```

**Cosine similarity** compares direction and ignores length. It is close to 1 for similar meaning. This is how search by embeddings works.

**Say it in an interview:** "A neural network layer is a matrix multiplication followed by a non-linear step."

## Probability

- **Conditional probability** P(A given B): how likely A is once you know B.
- **Independent** means that knowing one tells you nothing about the other.
- **Bayes' rule** updates a belief with new evidence: P(A|B) = P(B|A) x P(A) / P(B).

**Worked example.** 1% of messages are fraud. A filter catches 90% of fraud, and wrongly flags 5% of normal messages. A message is flagged. How likely is fraud?

```python
fraud, catch, false_alarm = 0.01, 0.90, 0.05
flagged = fraud * catch + (1 - fraud) * false_alarm
print(f"{fraud * catch / flagged:.0%}")
```

Output:

```text
15%
```

Most people guess 90%. The answer is low because normal messages are so common that their few mistakes outnumber the real fraud.

## Describing data

| Measure | Meaning | Watch out |
| --- | --- | --- |
| Mean | Average | Pulled by extreme values |
| Median | Middle value | Better for salaries and house prices |
| Variance, standard deviation | How spread out | Standard deviation is in the original units |
| Correlation | Moving together, from -1 to 1 | Straight-line links only, and not proof of cause |

**Distributions to know:** normal (heights, errors), binomial (successes out of n), Poisson (events per hour).

**Central limit theorem:** averages of large enough samples form roughly a normal shape, even if the data does not. This is why confidence intervals work.

## Is the difference real?

Model B scored higher than model A. Was it luck? A **permutation test** shuffles the labels many times and counts how often chance alone gives such a gap.

```python
import numpy as np

rng = np.random.default_rng(0)
a = np.array([71, 74, 70, 73, 72, 75, 71, 74])
b = np.array([76, 78, 75, 79, 74, 77, 78, 76])
real = b.mean() - a.mean()
both = np.concatenate([a, b])
gaps = []
for _ in range(10_000):
    rng.shuffle(both)
    gaps.append(both[8:].mean() - both[:8].mean())
p = np.mean(np.array(gaps) >= real)
print(round(float(real), 2), "p below 0.01:", bool(p < 0.01))
```

Output:

```text
4.12 p below 0.01: True
```

**A p-value** is the chance of a result at least this extreme **if there were no real difference**. It is **not** the chance that you are wrong.

| Error | Meaning | Example |
| --- | --- | --- |
| Type I | Seeing an effect that is not there | Launching a useless change |
| Type II | Missing a real effect | Dropping a good idea |

A tiny p-value can still describe a difference too small to matter. Report the size as well.

## How models learn: gradient descent

![Small steps downhill reach the lowest error](images/ai-gradient.svg)

The **loss** measures how wrong the model is. The **gradient** says which way is uphill, so you step the other way.

```python
import numpy as np

rng = np.random.default_rng(1)
x = rng.uniform(0, 1, 100)
y = 3 * x + 2 + rng.normal(0, 0.05, 100)       # the truth: slope 3, start 2

w, b, rate = 0.0, 0.0, 0.5                     # rate = learning rate
for _ in range(2000):
    error = w * x + b - y
    w -= rate * 2 * (error * x).mean()         # derivative of mean squared error
    b -= rate * 2 * error.mean()
print(round(float(w), 1), round(float(b), 1))
```

Output:

```text
3.0 2.0
```

- **Too large a learning rate:** it jumps about or explodes. **Too small:** it takes for ever.
- **Batch** uses all data for each step. **Mini-batch** uses a small part, and is what everyone uses.
- **Chain rule:** to find the effect of an early weight, multiply the effects along the way. That is backpropagation.

## Common mistakes

- Saying correlation proves cause. Ice cream sales and drowning both rise in summer.
- Trying 20 ideas and reporting the one with p below 0.05. One in 20 passes by luck.
- Quoting an average without the spread.

## Interview questions

**What does an eigenvector mean?**  
A direction that a matrix only stretches and does not turn. PCA uses those of the covariance matrix to find the directions with the most spread.

**Probability or likelihood?**  
Probability asks how likely the data is, given the model. Likelihood asks which model best explains the data you have.

**Why use log loss and not accuracy for training?**  
Accuracy changes in jumps, so it has no useful slope. Log loss is smooth and punishes confident mistakes.

**What is a 95% confidence interval?**  
If you repeated the study many times, about 95% of such intervals would contain the true value.

## Exercises

1. Redo the fraud example with 10% fraud. Explain the change in one sentence.
2. Change the learning rate to 1.5, then 0.001. Describe what happens.
3. Compare the mean and median of `[3, 4, 4, 5, 60]` lakh. Which would you quote?

---

[All AI pages](README.md) | [Next](02-core-machine-learning.md)
