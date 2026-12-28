# 2. Core machine learning

[Previous](01-maths-and-statistics.md) | [All AI pages](README.md) | [Next](03-evaluation.md)

**In short:** machine learning finds a pattern in examples and applies it to new cases. The hard part is being sure that it works on cases it has never seen.

**Think of it like this.** A student who memorises past papers scores well on those papers. The real test is a new one.

## The main types

| Type | You have | Examples |
| --- | --- | --- |
| Supervised | Examples with answers | Price prediction (regression), spam or not (classification) |
| Unsupervised | Examples with no answers | Grouping customers, finding odd payments |
| Self-supervised | Answers hidden in the data itself | Predicting the next word: how LLMs start |
| Reinforcement | Rewards for actions | Games, robots, tuning LLM behaviour |

## The workflow

1. What decision will change because of this prediction?
2. **Split** the data before anything else.
3. Set a **baseline**: the average, the most common class, or a simple rule.
4. Build a simple model, then a stronger one.
5. Compare with **cross-validation**. Touch the test set once, at the end.
6. Study the mistakes.
7. Deploy, watch, and retrain. See [page 6](06-mlops.md).

```python
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)

models = {
    "always the common class": DummyClassifier(),
    "logistic regression": make_pipeline(StandardScaler(), LogisticRegression()),
    "random forest": RandomForestClassifier(random_state=0),
}
for name, model in models.items():
    score = cross_val_score(model, X_train, y_train, cv=5).mean()
    print(f"{name}: {score:.2f}")
```

Output:

```text
always the common class: 0.63
logistic regression: 0.97
random forest: 0.97
```

The simple model does at least as well as the complex one here. **Then choose the simple one:** it is faster and easier to explain.

## Leakage: the most expensive mistake

**Leakage** means the model sees information it will not have in real life. Here the data is **pure noise**, so an honest score is about 0.5:

```python
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(0)
X, y = rng.normal(size=(100, 5000)), rng.integers(0, 2, 100)      # nothing to learn

best = SelectKBest(f_classif, k=20).fit_transform(X, y)           # WRONG: used every answer
leaky = cross_val_score(LogisticRegression(), best, y, cv=5).mean()

honest_model = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
honest = cross_val_score(honest_model, X, y, cv=5).mean()         # chosen inside each fold
print("leaky looks great:", bool(leaky > 0.8), "| honest looks like guessing:", bool(honest < 0.65))
```

Output:

```text
leaky looks great: True | honest looks like guessing: True
```

**Common sources:** scaling or filling gaps before the split, random splits on dated data, the same person in both train and test, and a column written **after** the outcome, such as "refund reason" when predicting refunds.

## Overfitting and underfitting

![Training error keeps falling, but error on new data turns up again](images/ai-overfit.svg)

```python
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(1000, noise=0.35, random_state=0)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)
for depth in (1, 5, None):
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)
    print(depth, round(tree.score(X_train, y_train), 2), round(tree.score(X_test, y_test), 2))
```

Output:

```text
1 0.81 0.78
5 0.91 0.87
None 1.0 0.81
```

| | Training score | New data | Do this |
| --- | --- | --- | --- |
| Underfitting (high bias) | Low | Low | Better features, stronger model |
| Good | High | Nearly as high | Stop |
| Overfitting (high variance) | Very high | Clearly lower | More data, simpler model, regularisation, early stopping |

**Regularisation** adds a cost for large weights. **L1** can push weights to exactly zero, and so drops features. **L2** shrinks them all smoothly.

## Algorithms worth knowing well

| Algorithm | Idea | Strength | Weakness |
| --- | --- | --- | --- |
| Linear regression | Fit a line | Clear, fast | Straight lines only |
| Logistic regression | A line turned into a probability | Strong baseline | Needs good features |
| Decision tree | Questions, one after another | Easy to explain | Overfits |
| Random forest | Many varied trees **vote** | Works with little tuning | Large |
| Gradient boosting | Each tree **corrects** the last ones | Often best on tables | Needs tuning |
| SVM | The widest gap between classes | Good on small data | Slow on large data |
| KNN | Copy the nearest neighbours | No training | Slow to predict, needs scaling |
| Naive Bayes | Bayes, assuming independent features | Fast on text | The assumption is rarely true |
| K-means | Move centres until groups settle | Simple, quick | You choose K. Round groups only |
| PCA | Keep the directions with most spread | Fewer columns | Harder to explain |

**Needs scaling:** KNN, SVM, K-means, PCA, neural networks, and regularised linear models. **Does not:** trees and forests.

**For tables, start with gradient boosting or a forest,** not deep learning. For images, sound and text, use deep learning.

## Features

- **Categories:** one-hot for a few values. For many values, target encoding, done inside each fold.
- **Missing values:** fill with the median, and add a column saying "was missing". The gap itself may carry meaning.
- **Dates:** day of week, month, holiday, days since the last event.
- **Skewed numbers,** such as income: try a logarithm.

## Common mistakes

- No baseline, so nobody knows whether 85% is good.
- Tuning on the test set. It then becomes training data.
- Balancing classes **before** splitting. Copies land on both sides.
- Reporting one score with no spread across folds.

## Interview questions

**Bagging or boosting?**  
Bagging trains models separately and averages them, which lowers variance. Boosting trains them in order, each fixing earlier errors, which mainly lowers bias.

**Why does a random forest use random features at each split?**  
So the trees differ. Averaging helps only when their mistakes are different.

**How do you choose K in K-means?**  
Look for the elbow in the error curve and the silhouette score, then check that the groups make sense to the people who will use them.

**Parametric or non-parametric?**  
A parametric model has a fixed number of parameters, like linear regression. A non-parametric one can grow with the data, like KNN.

**What do you do with 1,000 columns and 200 rows?**  
Strong regularisation or fewer features, a simple model, careful cross-validation, and more data if possible.

## Exercises

1. Write linear regression with NumPy only, and compare it with Scikit-learn.
2. Take a public dataset. Beat a baseline, and explain your ten worst errors.
3. Add leakage to your own project on purpose, and see how much the score rises.

---

[Previous](01-maths-and-statistics.md) | [All AI pages](README.md) | [Next](03-evaluation.md)
