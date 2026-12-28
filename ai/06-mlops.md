# 6. MLOps: from notebook to real use

[Previous](05-generative-ai.md) | [All AI pages](README.md) | [Next](07-cloud-ai.md)

**In short:** MLOps makes models repeatable, deployable and watched. Normal software breaks loudly. A model can go wrong **silently**.

**Think of it like this.** Cooking one good meal is a notebook. Running a restaurant that serves the same meal every day is MLOps.

![Data, training, release and monitoring form a loop](images/ai-mlops.svg)

## What must be saved

To repeat a result you need **all four**: code, data, settings and environment.

```python
import hashlib, json, pickle
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

X, y = load_iris(return_X_y=True)
settings = {"C": 1.0, "max_iter": 500}
model = LogisticRegression(**settings).fit(X, y)

card = {
    "data": hashlib.sha256(X.tobytes() + y.tobytes()).hexdigest()[:8],   # changes if the data does
    "settings": settings,
    "train_accuracy": round(model.score(X, y), 2),
}
restored = pickle.loads(pickle.dumps(model))
print(json.dumps({k: v for k, v in card.items() if k != "data"}), len(card["data"]))
print("same predictions:", (restored.predict(X) == model.predict(X)).all())
```

Output:

```text
{"settings": {"C": 1.0, "max_iter": 500}, "train_accuracy": 0.97} 8
same predictions: True
```

Never load a pickle from someone you do not trust. It can run code. Tools such as **MLflow** save these records, and a **model registry** stores versions with their status.

## Ways to serve a model

| Way | Use when | Example |
| --- | --- | --- |
| Batch | Answers can wait | Tonight's list of customers to call |
| Online API | Needed now | Fraud check during payment |
| Streaming | Events never stop | Sensor alerts |
| On the device | Private, offline or instant | Phone keyboard |

**Start with batch if you can.** It is the simplest and cheapest.

A minimal API, which needs `fastapi` and a saved model:

```python
from contextlib import asynccontextmanager

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

class Features(BaseModel):
    cgpa: float = Field(ge=0, le=10)              # bad input is refused with a clear message
    projects: int = Field(ge=0, le=50)

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = joblib.load("model.joblib")  # once at the start, not on every request
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/v1/predict")
def predict(f: Features):
    p = app.state.model.predict_proba([[f.cgpa, f.projects]])[0, 1]
    return {"probability": round(float(p), 3), "model_version": "2027-01-04"}
```

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py model.joblib ./
RUN useradd --create-home runner
USER runner
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
```

## Releasing safely

| Method | How it works |
| --- | --- |
| **Shadow** | The new model runs silently beside the old one, and you compare |
| **Canary** | 5% of traffic first, then more |
| **A/B test** | Random groups, to measure the effect on users |
| **Blue-green** | Two full copies, switched at once |

**Always keep a quick way back.**

## Watching a model

| Watch | Examples |
| --- | --- |
| Service | Speed, errors, cost |
| Inputs | Missing values, new categories, changed ranges |
| Predictions | Suddenly many more "yes" |
| Results | Real accuracy, once the true answers arrive |

### Drift

- **Data drift:** the inputs change. A new city, a new kind of user.
- **Concept drift:** the **meaning** changes. Fraudsters find a new trick, so the same inputs now need a different answer.
- **Training-serving skew:** the feature is calculated differently in training and in real use. It is often a bug, and very common.

The **population stability index (PSI)** compares two sets of values:

```python
import numpy as np

def psi(old, new, bins=10):
    edges = np.quantile(old, np.linspace(0, 1, bins + 1))[1:-1]
    share = lambda v: np.clip(np.bincount(np.searchsorted(edges, v), minlength=bins) / len(v), 1e-4, None)
    a, b = share(old), share(new)
    return float(((b - a) * np.log(b / a)).sum())

rng = np.random.default_rng(0)
january = rng.normal(50, 10, 5000)
print("same kind of data:", psi(january, rng.normal(50, 10, 5000)) < 0.1)
print("shifted data:", psi(january, rng.normal(58, 10, 5000)) > 0.25)
```

Output:

```text
same kind of data: True
shifted data: True
```

A common rule of thumb: below 0.1 is stable, and above 0.25 needs a look. Drift is a **warning**. It does not prove that results are worse.

## When to retrain

On a schedule, when drift or poor results cross a limit, or when enough new data arrives. **Never release automatically without checks:** the new model must beat the current one on recent data and on important groups.

## Tests for ML

| Test | Example |
| --- | --- |
| Data | No negative ages. No more than 2% missing |
| Code | The feature function gives known results |
| Model | Beats the baseline. No group falls below a limit |
| Behaviour | Changing a name does not change a loan decision |
| Service | Bad input returns a clear error. Fast enough |

## Pipelines and features

A **pipeline** runs data checks, training, evaluation and release as separate repeatable steps. Airflow and Kubeflow are common choices. A **feature store** keeps one definition of each feature for training and live use, which prevents skew. Small teams rarely need one at first.

## Common mistakes

- Building a platform before one model is useful.
- Watching only server health.
- Being unable to say which data trained the live model.
- Having no owner for the model after launch.

## Interview questions

**How is MLOps different from DevOps?**  
Data and models change as well as code. So you also version data, test model quality, and watch for drift.

**How do you deploy a model that takes 3 seconds?**  
First ask whether batch or a queue would do. If not, use a smaller model, quantisation, batching, caching or better hardware, and measure each.

**A model works offline and fails live. What do you check?**  
Skew between training and live features, leakage, old data, different users, and then bugs in the service.

**True labels arrive after 60 days. How do you watch it?**  
Track inputs, predictions and early signals, label a small sample by hand, and compare fully once the labels arrive.

## Exercises

1. Wrap your ML project in an API and a container.
2. Save the predictions for a week and plot them. What changed?
3. Write three data checks that would have caught a real problem in your dataset.

---

[Previous](05-generative-ai.md) | [All AI pages](README.md) | [Next](07-cloud-ai.md)
