# 9. 100 AI and ML interview questions

[Previous](08-eight-week-plan.md) | [All AI pages](README.md)

**How to use this page:** answer each one **aloud** before opening it. Give the answer first, then the reason, then an example from your own project.

Levels: **Basic** (expected from everyone), **Medium** (most ML roles), **Advanced** (stronger companies and ML engineer roles). The answers are short on purpose. In an interview, add your own example.

## Maths and statistics

**1. What is the difference between mean and median?** (Basic)

<details>
<summary>Answer</summary>

The mean is the average, and extreme values pull it. The median is the middle value. For salaries, the median describes a typical person better.

</details>

**2. What does standard deviation tell you?** (Basic)

<details>
<summary>Answer</summary>

How far values usually are from the mean, in the same units as the data.

</details>

**3. What is conditional probability?** (Basic)

<details>
<summary>Answer</summary>

The chance of one event once you know another has happened, such as rain given dark clouds.

</details>

**4. Explain Bayes' rule with an example.** (Medium)

<details>
<summary>Answer</summary>

It updates a belief with evidence. If a disease is rare, a positive result from a good test can still be more likely a false alarm, because healthy people are so many.

</details>

**5. Correlation or causation?** (Basic)

<details>
<summary>Answer</summary>

Correlation means two things move together. Causation means one makes the other happen. You usually need an experiment to show it.

</details>

**6. What is a p-value?** (Medium)

<details>
<summary>Answer</summary>

The chance of a result at least this extreme if there were no real effect. It is not the chance that the effect is false.

</details>

**7. What are Type I and Type II errors?** (Basic)

<details>
<summary>Answer</summary>

Type I is a false alarm. Type II is a miss. Lowering one usually raises the other, unless you collect more data.

</details>

**8. What does the central limit theorem say?** (Medium)

<details>
<summary>Answer</summary>

Averages of large enough samples are roughly normally distributed, even when the data is not. It supports many tests and intervals.

</details>

**9. What is a gradient?** (Basic)

<details>
<summary>Answer</summary>

The direction in which a function rises fastest. Training steps the opposite way to lower the loss.

</details>

**10. What does the learning rate control?** (Medium)

<details>
<summary>Answer</summary>

The size of each step. Too high and training jumps or diverges. Too low and it is slow or gets stuck.

</details>

**11. What does PCA do?** (Medium)

<details>
<summary>Answer</summary>

It finds the directions with the most spread and keeps the top few, so there are fewer columns. Scale the data first.

</details>

**12. Why use cosine similarity for text?** (Basic)

<details>
<summary>Answer</summary>

It compares direction and not length, so a short and a long text on the same subject can still match.

</details>

## Core machine learning

**13. Supervised or unsupervised learning?** (Basic)

<details>
<summary>Answer</summary>

Supervised learning has the correct answers to learn from. Unsupervised learning looks for structure without them.

</details>

**14. Classification or regression?** (Basic)

<details>
<summary>Answer</summary>

Classification predicts a category. Regression predicts a number.

</details>

**15. What is overfitting, and how do you spot it?** (Basic)

<details>
<summary>Answer</summary>

The model learns noise in the training data. The training score is high and the score on new data is clearly lower.

</details>

**16. Name four ways to reduce overfitting.** (Basic)

<details>
<summary>Answer</summary>

More data, a simpler model, regularisation, and early stopping. Dropout and data augmentation help neural networks.

</details>

**17. Explain bias and variance.** (Medium)

<details>
<summary>Answer</summary>

Bias is error from being too simple. Variance is error from being too sensitive to the training data. You look for the balance that gives the lowest error on new data.

</details>

**18. What is cross-validation?** (Basic)

<details>
<summary>Answer</summary>

Split the training data into parts, train on all but one, test on that one, and rotate. The average is steadier than a single split.

</details>

**19. What is data leakage? Give an example.** (Medium)

<details>
<summary>Answer</summary>

The model sees something it will not have in real use. Scaling before splitting is one. Another is a "date account closed" column when predicting who will leave.

</details>

**20. L1 or L2 regularisation?** (Medium)

<details>
<summary>Answer</summary>

L1 can push weights to exactly zero, which selects features. L2 shrinks all weights smoothly and suits correlated features.

</details>

**21. Why is it called logistic regression if it classifies?** (Basic)

<details>
<summary>Answer</summary>

It fits a linear model for the log-odds and turns that into a probability. The class comes from a threshold on it.

</details>

**22. How does a decision tree choose a split?** (Medium)

<details>
<summary>Answer</summary>

It tries splits and keeps the one that makes the groups purest, measured by Gini impurity or information gain.

</details>

**23. Why does a random forest beat one tree?** (Medium)

<details>
<summary>Answer</summary>

Its trees see different rows and features, so they make different mistakes. Averaging cancels many of them.

</details>

**24. Random forest or gradient boosting?** (Medium)

<details>
<summary>Answer</summary>

A forest builds trees independently and is hard to break. Boosting builds them in order to fix errors. It is often more accurate but needs more tuning.

</details>

**25. Which models need feature scaling?** (Basic)

<details>
<summary>Answer</summary>

Those using distance or gradients: KNN, SVM, K-means, PCA and neural networks. Trees do not.

</details>

**26. How do you handle missing values?** (Medium)

<details>
<summary>Answer</summary>

Ask why they are missing. Then fill with a median or a model, add a "was missing" column, or use a model that accepts gaps. Learn the fill values from training data only.

</details>

**27. How do you handle imbalanced classes?** (Medium)

<details>
<summary>Answer</summary>

Choose a suitable metric, use class weights, tune the threshold, and resample only the training data if needed.

</details>

**28. How do you encode a column with 10,000 categories?** (Medium)

<details>
<summary>Answer</summary>

Target encoding inside each fold, hashing, grouping rare values, or learned embeddings. One-hot would create far too many columns.

</details>

**29. How does K-means work?** (Basic)

<details>
<summary>Answer</summary>

Place K centres, assign each point to the nearest, move each centre to the average of its points, and repeat until nothing changes.

</details>

**30. When would you choose a simple model over a better-scoring one?** (Medium)

<details>
<summary>Answer</summary>

When the gain is small and people need explanations, quick answers or easy maintenance.

</details>

**31. How do you tune hyperparameters?** (Medium)

<details>
<summary>Answer</summary>

Random or Bayesian search with cross-validation. Start wide, set a time limit, and keep the test set out of it.

</details>

**32. What is the curse of dimensionality?** (Advanced)

<details>
<summary>Answer</summary>

With many features, points become far apart and distances lose meaning, so much more data is needed.

</details>

**33. How do you explain a model's prediction?** (Medium)

<details>
<summary>Answer</summary>

Coefficients for linear models, permutation importance for the whole model, and SHAP values for one prediction. They describe the model, not the real cause.

</details>

**34. Two features are highly correlated. Does it matter?** (Advanced)

<details>
<summary>Answer</summary>

Predictions may be fine, but linear coefficients become unstable and importance is shared between them. Drop one, combine them, or use L2.

</details>

## Evaluation

**35. What are precision and recall?** (Basic)

<details>
<summary>Answer</summary>

Precision: of those flagged, how many were right. Recall: of the real cases, how many were found.

</details>

**36. Why can accuracy mislead?** (Basic)

<details>
<summary>Answer</summary>

If 99% of cases are normal, always answering "normal" scores 99% and finds nothing.

</details>

**37. When do you prefer recall?** (Medium)

<details>
<summary>Answer</summary>

When missing a case costs more than a false alarm, as in fraud or disease screening.

</details>

**38. What is F1, and when is it a poor choice?** (Medium)

<details>
<summary>Answer</summary>

The harmonic mean of precision and recall. It is poor when the two mistakes have very different costs, because it weighs them equally.

</details>

**39. Explain ROC AUC simply.** (Medium)

<details>
<summary>Answer</summary>

The chance that a random positive gets a higher score than a random negative. 0.5 is guessing and 1 is perfect ranking.

</details>

**40. ROC or precision-recall curve for rare events?** (Advanced)

<details>
<summary>Answer</summary>

Precision-recall. ROC can look good because the huge number of true negatives hides many false alarms.

</details>

**41. MAE or RMSE?** (Basic)

<details>
<summary>Answer</summary>

MAE is the average error and easy to explain. RMSE punishes large errors more.

</details>

**42. How do you choose a classification threshold?** (Medium)

<details>
<summary>Answer</summary>

Put a cost on each kind of mistake, work out the total at several thresholds on validation data, and take the lowest.

</details>

**43. How do you split time-based data?** (Medium)

<details>
<summary>Answer</summary>

Train on earlier dates and test on later ones. A random split lets the model see the future.

</details>

**44. What is calibration?** (Advanced)

<details>
<summary>Answer</summary>

Whether predicted probabilities match reality. Of the cases given 70%, about 70% should happen. It matters when the probability itself drives a decision.

</details>

**45. Why keep validation and test sets separate?** (Medium)

<details>
<summary>Answer</summary>

You choose settings on validation, so it becomes slightly optimistic. The untouched test set gives the honest final score.

</details>

**46. Offline results improved but the A/B test did not. Why?** (Medium)

<details>
<summary>Answer</summary>

The metric may not match the user's goal, the offline data may be old, or the new model may be slower. The test may also be too small.

</details>

## Deep learning

**47. Why do neural networks need activation functions?** (Basic)

<details>
<summary>Answer</summary>

Without them, many layers equal one linear layer, so curved patterns cannot be learned.

</details>

**48. What is backpropagation?** (Basic)

<details>
<summary>Answer</summary>

The chain rule applied from the loss backwards, giving each weight its share of the error.

</details>

**49. Epoch, batch and iteration?** (Basic)

<details>
<summary>Answer</summary>

An epoch is one pass over the data. A batch is the group used for one step. An iteration is one such step.

</details>

**50. What are vanishing gradients?** (Medium)

<details>
<summary>Answer</summary>

Signals shrink as they pass back through many layers, so early layers barely learn. ReLU, residual connections and normalisation help.

</details>

**51. What does dropout do?** (Basic)

<details>
<summary>Answer</summary>

It switches off random units in training so the network does not depend on a few. It is off when predicting.

</details>

**52. Batch normalisation or layer normalisation?** (Medium)

<details>
<summary>Answer</summary>

Batch norm uses statistics across the batch. Layer norm uses one example at a time, so it suits Transformers.

</details>

**53. Why are CNNs good for images?** (Basic)

<details>
<summary>Answer</summary>

A small filter is reused across the whole image, so it needs few weights and finds a pattern anywhere.

</details>

**54. What is transfer learning?** (Medium)

<details>
<summary>Answer</summary>

Starting from a model trained on a large dataset, and adapting it to your task. It needs far less data.

</details>

**55. Your loss becomes NaN. What do you check?** (Medium)

<details>
<summary>Answer</summary>

The learning rate, invalid inputs, division by zero or log of zero, and exploding gradients. Clip gradients and test one batch.

</details>

**56. Adam or SGD?** (Medium)

<details>
<summary>Answer</summary>

Adam adapts the step for each weight and works quickly. SGD with momentum can generalise well but needs more tuning.

</details>

**57. Why did Transformers replace RNNs for text?** (Medium)

<details>
<summary>Answer</summary>

They process all positions together, so training is faster, and any word can look directly at any other.

</details>

**58. Explain query, key and value.** (Medium)

<details>
<summary>Answer</summary>

The query is what a word is looking for, the key is what each word offers, and the value is what it passes on. Matching a query with the keys gives the weights for the values.

</details>

**59. Why is attention divided by the square root of the key size?** (Advanced)

<details>
<summary>Answer</summary>

Large vectors give large scores, which make softmax too sharp and gradients tiny. Dividing keeps the scale steady.

</details>

**60. What is a residual connection?** (Advanced)

<details>
<summary>Answer</summary>

It adds a layer's input to its output, so gradients have a direct path back and very deep networks can train.

</details>

## Generative AI

**61. What is a token?** (Basic)

<details>
<summary>Answer</summary>

A piece of text the model reads and writes, often part of a word. Cost and limits are counted in tokens.

</details>

**62. What does temperature do?** (Basic)

<details>
<summary>Answer</summary>

It changes how varied the choice of the next token is. Low is more predictable, high is more varied.

</details>

**63. What is a context window?** (Basic)

<details>
<summary>Answer</summary>

The most tokens the model can consider at once, usually counting both your input and its output.

</details>

**64. Why do LLMs make things up?** (Basic)

<details>
<summary>Answer</summary>

They produce likely text and do not check facts. Sources, refusals and checks reduce it, but do not remove it.

</details>

**65. What is RAG?** (Basic)

<details>
<summary>Answer</summary>

Find relevant passages first, then ask the model to answer from them. It adds current, private knowledge, and sources.

</details>

**66. RAG or fine-tuning?** (Medium)

<details>
<summary>Answer</summary>

RAG for facts that change or need sources. Fine-tuning for style, format or a narrow behaviour. They can be combined.

</details>

**67. What is an embedding?** (Basic)

<details>
<summary>Answer</summary>

A vector that places similar meanings close together, used for search and grouping.

</details>

**68. How do you choose a chunk size?** (Medium)

<details>
<summary>Answer</summary>

Test several on real questions, and measure how often the right passage is retrieved. Follow the document's own sections where possible.

</details>

**69. What is hybrid search?** (Medium)

<details>
<summary>Answer</summary>

Keyword and embedding search together. Keywords catch exact codes and names, and embeddings catch meaning.

</details>

**70. What does a reranker do?** (Medium)

<details>
<summary>Answer</summary>

It takes the first results and scores each one against the question more carefully, so the best rise to the top.

</details>

**71. How do you evaluate a RAG system?** (Medium)

<details>
<summary>Answer</summary>

Test retrieval and answers separately on a fixed set of real questions, including some that should be refused. Track speed and cost.

</details>

**72. What are the risks of using an LLM as a judge?** (Advanced)

<details>
<summary>Answer</summary>

It may favour longer answers, the first option or its own style. Compare it with human marks and change the order of options.

</details>

**73. What is prompt injection?** (Medium)

<details>
<summary>Answer</summary>

Text from a user or document that tries to override your instructions. Limit tool permissions, treat content as data, and require approval for risky actions.

</details>

**74. What is an AI agent?** (Medium)

<details>
<summary>Answer</summary>

A loop in which a model chooses tools step by step towards a goal, while your code enforces limits.

</details>

**75. When should you not use an agent?** (Medium)

<details>
<summary>Answer</summary>

When the steps are known. A fixed workflow is cheaper, faster and easier to test.

</details>

**76. What is LoRA?** (Advanced)

<details>
<summary>Answer</summary>

A way to fine-tune by training small added matrices while the original weights stay fixed. It needs much less memory.

</details>

**77. What is quantisation?** (Advanced)

<details>
<summary>Answer</summary>

Storing weights with fewer bits, such as 4 or 8. The model becomes smaller and often faster, with some loss of quality to measure.

</details>

**78. How do you cut the cost of an LLM feature?** (Medium)

<details>
<summary>Answer</summary>

A smaller model for easy cases, shorter context, caching, output limits and batching, with quality measured again after each change.

</details>

## MLOps

**79. What is MLOps?** (Basic)

<details>
<summary>Answer</summary>

The practices that make models repeatable, deployable and monitored. It covers data and models as well as code.

</details>

**80. What must you save to reproduce a model?** (Medium)

<details>
<summary>Answer</summary>

Code, data version, settings, random seed and environment.

</details>

**81. Batch or online prediction?** (Basic)

<details>
<summary>Answer</summary>

Batch works out many answers in advance and is simpler. Online answers one request immediately.

</details>

**82. Data drift or concept drift?** (Medium)

<details>
<summary>Answer</summary>

Data drift: the inputs change. Concept drift: the link between inputs and the answer changes.

</details>

**83. What is training-serving skew?** (Medium)

<details>
<summary>Answer</summary>

A feature is calculated differently in training and in live use. Share the same code, and compare logged values.

</details>

**84. What is a canary release?** (Medium)

<details>
<summary>Answer</summary>

Send a small share of traffic to the new model, watch it, and increase slowly. You can go back quickly.

</details>

**85. What is shadow deployment?** (Medium)

<details>
<summary>Answer</summary>

The new model receives real traffic but its answers are not used. You compare it safely with the current one.

</details>

**86. When should a model be retrained?** (Medium)

<details>
<summary>Answer</summary>

On a schedule, when quality or drift crosses a limit, or when enough new data arrives. It must beat the live model before release.

</details>

**87. What is a model registry?** (Basic)

<details>
<summary>Answer</summary>

A store of model versions with their metrics, source and status, such as testing or live.

</details>

**88. What is a feature store for?** (Advanced)

<details>
<summary>Answer</summary>

One shared definition of each feature for both training and live use, with correct values for past dates. It is worth it when many models share features.

</details>

**89. What tests would you write for an ML system?** (Medium)

<details>
<summary>Answer</summary>

Data checks, tests for feature code, a minimum quality against the baseline, quality for each group, and service tests.

</details>

## Cloud

**90. How do you choose between a ready-made API, an LLM and a custom model?** (Medium)

<details>
<summary>Answer</summary>

Start with the simplest that meets the need. A custom model makes sense when quality, control, privacy or cost at scale requires it.

</details>

**91. What is BigQuery ML good for?** (Medium)

<details>
<summary>Answer</summary>

Standard models on tables already in BigQuery, built with SQL and without moving data.

</details>

**92. How do you keep cloud ML costs under control?** (Medium)

<details>
<summary>Answer</summary>

Batch jobs, scaling to zero, the smallest machine that works, deleting idle endpoints and notebooks, and budget alerts.

</details>

## Scenarios

**93. Design a system to predict late deliveries.** (Advanced)

<details>
<summary>Answer</summary>

Ask who acts on it and when. Baseline: the average for that route. Features known at dispatch time only. Split by date. Batch predictions each morning. Measure MAE and the share caught, watch drift, and retrain.

</details>

**94. Your fraud model's recall fell last week. What do you do?** (Advanced)

<details>
<summary>Answer</summary>

Check that data is arriving correctly, then recent changes, then drift by group. Look at missed cases for a new pattern. Adjust the threshold or add a rule for now, then retrain.

</details>

**95. You have only 200 labelled examples. What next?** (Medium)

<details>
<summary>Answer</summary>

Use a pretrained model or a simple one, cross-validate, label the most uncertain cases next, and be honest about the uncertainty.

</details>

**96. A model treats one group worse. What do you do?** (Advanced)

<details>
<summary>Answer</summary>

Measure errors for each group, check the data and labels, and look for features that stand in for the group. Then improve data, adjust training or the threshold, and involve the people affected and legal advice.

</details>

**97. Build a chatbot for a bank's policies.** (Advanced)

<details>
<summary>Answer</summary>

RAG over approved documents, with sources and dates. Refuse when unsure, pass to a person, filter by permission, protect personal data, test before launch, and log for review. No account actions without strong checks.

</details>

**98. Your manager wants AI for a problem a rule can solve. What do you say?** (Medium)

<details>
<summary>Answer</summary>

Show the rule as the baseline, with its cost and accuracy. Suggest ML only if it clearly beats it, and agree on how that would be measured.

</details>

**99. Reduce the response time of an LLM app from 8 seconds to 2.** (Advanced)

<details>
<summary>Answer</summary>

Measure each step first. Then shorten the context, use a smaller model where quality allows, run searches in parallel, cache, and stream the reply so that text appears sooner.

</details>

**100. Tell me about a model that failed.** (Medium)

<details>
<summary>Answer</summary>

Use a true story: what you expected, what happened, how you found the cause, and what you changed. Admitting the mistake clearly matters most.

</details>

## Score yourself

| Correct, aloud, without help | Next step |
| --- | --- |
| Below 40 | Follow the [eight-week plan](08-eight-week-plan.md) from week 1 |
| 40 to 69 | Study the weak sections, and start applying |
| 70 or more | Spend your time on mock interviews and your project |

Asked something that is not here? Add it, in your own words. See the [contributing guide](../CONTRIBUTING.md).

---

[Previous](08-eight-week-plan.md) | [All AI pages](README.md)
