# 3. Evaluating models

[Previous](02-core-machine-learning.md) | [All AI pages](README.md) | [Next](04-deep-learning.md)

**In short:** choose the metric from the **cost of each mistake**, not from habit.

**Think of it like this.** A smoke alarm that never misses a fire but rings at every toast is annoying. One that never rings by mistake but sleeps through a fire is deadly. Which mistake costs more?

## The four outcomes

| | Predicted yes | Predicted no |
| --- | --- | --- |
| **Really yes** | True positive | False negative (missed) |
| **Really no** | False positive (false alarm) | True negative |

- **Precision:** of those flagged, how many were right? TP / (TP + FP)
- **Recall:** of the real ones, how many did we find? TP / (TP + FN)
- **F1:** a balance of the two, which is low if either is low.

## Why accuracy misleads

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score

real = [0] * 98 + [1] * 2                     # 2 frauds in 100
lazy = [0] * 100                              # "nothing is ever fraud"
print(accuracy_score(real, lazy), recall_score(real, lazy))

careful = [0] * 95 + [1] * 5                  # flags 5, including both frauds
print(accuracy_score(real, careful), recall_score(real, careful), precision_score(real, careful))
```

Output:

```text
0.98 0.0
0.97 1.0 0.4
```

The lazy model has **higher** accuracy and is worthless.

## The threshold is a business decision

Most models give a probability. **You** choose where "yes" begins.

![Moving the threshold trades missed cases for false alarms](images/ai-threshold.svg)

```python
import numpy as np

real = np.array([0, 0, 0, 0, 0, 1, 0, 1, 1, 1])
prob = np.array([.05, .1, .2, .3, .35, .4, .6, .7, .8, .95])
MISSED, FALSE_ALARM = 500, 50                 # rupees lost for each mistake

for cut in (0.3, 0.38, 0.5, 0.75):
    said = prob >= cut
    missed = int(((real == 1) & ~said).sum())
    alarms = int(((real == 0) & said).sum())
    print(f"cut {cut}: missed {missed}, false alarms {alarms}, cost {missed * MISSED + alarms * FALSE_ALARM}")
```

Output:

```text
cut 0.3: missed 0, false alarms 3, cost 150
cut 0.38: missed 0, false alarms 1, cost 50
cut 0.5: missed 1, false alarms 1, cost 550
cut 0.75: missed 2, false alarms 0, cost 1000
```

The usual 0.5 is not the cheapest here. Choose the threshold on **validation** data, not on the test set.

## Which metric?

| Situation | Metric |
| --- | --- |
| Balanced classes, equal costs | Accuracy |
| Missing a case is costly: disease, fraud | Recall, with a minimum precision |
| False alarms are costly: blocking users, spam | Precision, with a minimum recall |
| Ranking quality, balanced classes | ROC AUC |
| Ranking quality, rare positives | Precision-recall AUC |
| The probability itself is used | Log loss, calibration |
| Search and recommendations | Precision at K, recall at K, NDCG |

**For numbers:**

| Metric | Meaning | Note |
| --- | --- | --- |
| MAE | Average size of the error | Easy to explain |
| RMSE | Punishes large errors more | Same units as the target |
| MAPE | Average percentage error | Breaks near zero |
| R² | Share of variation explained | Can be below 0 on new data |

**ROC AUC in plain words:** pick one real yes and one real no. It is the chance that the model scores the yes higher. 0.5 is guessing.

## Splitting honestly

| Data | Split |
| --- | --- |
| Independent rows | Random, stratified by class |
| Several rows per person | By person: `GroupKFold` |
| Dated data | Train on the past, test on the future: `TimeSeriesSplit` |

```python
from sklearn.model_selection import TimeSeriesSplit

for train, test in TimeSeriesSplit(n_splits=3).split(range(8)):
    print("train", train.tolist(), "test", test.tolist())
```

Output:

```text
train [0, 1] test [2, 3]
train [0, 1, 2, 3] test [4, 5]
train [0, 1, 2, 3, 4, 5] test [6, 7]
```

Three parts have three jobs: **training** fits the model, **validation** chooses settings, **test** gives the final honest score.

## Beyond one number

- **Slices:** check each group separately, such as city, language, device or gender. A good average can hide a bad result for some people.
- **Calibration:** when it says 80%, is it right about 80% of the time?
- **Error analysis:** read 50 mistakes and sort them by cause. This gives better ideas than any tuning.
- **Online testing:** a better score offline may not help users. An A/B test tells you.

## Common mistakes

- Comparing two models on different test data.
- Using ROC AUC for 1 positive in 10,000. It can look excellent while most alarms are false.
- Celebrating a rise of 0.2% that is smaller than the change between folds.

## Interview questions

**Precision or recall for cancer screening?**  
Recall first, because a missed case can be fatal. A second test then removes the false alarms.

**Accuracy is 99%. Are you happy?**  
Not yet. I would ask how common each class is, what the baseline scores, and what each mistake costs.

**What is macro and micro averaging?**  
Macro averages the score of each class equally. Micro counts every example equally, so large classes dominate.

**Offline metrics went up and sales went down. Why?**  
Perhaps the metric does not match the goal, the test data is old, the new model is slower, or it changed what users see. Check with an A/B test and slices.

**How would you evaluate with no labels?**  
Label a small sample by hand, use a later outcome as the label, compare with a simple rule, and ask experts to judge pairs of results.

## Exercises

1. Work out precision, recall and F1 by hand for TP 40, FP 10, FN 20.
2. Change the costs in the threshold sample. When does 0.5 become best?
3. Choose a metric for food delivery times, and defend it.

<details>
<summary>Answer to 1</summary>

```python
tp, fp, fn = 40, 10, 20
p, r = tp / (tp + fp), tp / (tp + fn)
print(round(p, 2), round(r, 2), round(2 * p * r / (p + r), 2))
```

Output:

```text
0.8 0.67 0.73
```

</details>

---

[Previous](02-core-machine-learning.md) | [All AI pages](README.md) | [Next](04-deep-learning.md)
