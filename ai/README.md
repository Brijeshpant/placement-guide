# AI and machine learning

Nine pages, from the maths to a deployed system, plus 100 interview questions. Samples with an output were run with the versions in [`requirements.txt`](requirements.txt).

| Page | The main idea |
| --- | --- |
| [1. Maths and statistics for AI](01-maths-and-statistics.md) | Vectors, probability, spread, and learning by going downhill |
| [2. Core machine learning](02-core-machine-learning.md) | Baselines, leakage, overfitting, and which algorithm when |
| [3. Evaluating models](03-evaluation.md) | Choose the metric from the cost of each mistake |
| [4. Deep learning and Transformers](04-deep-learning.md) | Training loops, CNNs, and attention built from scratch |
| [5. Generative AI, RAG and agents](05-generative-ai.md) | Give the model the right information, then check its answers |
| [6. MLOps](06-mlops.md) | Release, watch and retrain. Models can fail silently |
| [7. AI on the cloud](07-cloud-ai.md) | Google Cloud, AWS and Azure, with the 2026 name changes |
| [8. Eight-week interview plan](08-eight-week-plan.md) | What to learn, build and practise each week |
| [9. 100 interview questions](09-100-questions.md) | Short answers, sorted by topic and level |

## What to learn, by priority

| Essential for freshers | Good to have | Sets you apart |
| --- | --- | --- |
| Python, NumPy, Pandas, Scikit-learn | Gradient boosting | RAG with measured results |
| Probability and basic statistics | SVM, KNN, K-means, PCA | A deployed and monitored model |
| Linear and logistic regression, trees, forests | Neural networks and CNN basics | Fine-tuning a small model |
| Overfitting, leakage, cross-validation, metrics | Embeddings, Transformers in outline | Agents with limits and tests |
| Your own project, in depth | One cloud, at a basic level | Cost and speed improvements |

## Start here

| You are | Begin with |
| --- | --- |
| New to Python | [Python in depth](../languages/python/README.md) |
| New to ML | Page 1, then in order |
| Good at coding, and want LLM roles | Page 3, then 5 and 6 |
| Interviewing within a month | Page 9 to find gaps, then [the short plan](08-eight-week-plan.md#adjust-it) |

## Run the samples

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r ai/requirements.txt
```
