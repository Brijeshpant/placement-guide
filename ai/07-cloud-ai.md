# 7. AI on the cloud

[Previous](06-mlops.md) | [All AI pages](README.md) | [Next](08-eight-week-plan.md)

**In short:** learn the **kinds** of service, not hundreds of names. The names change often, and the ideas do not.

**Last checked: 28 December 2026.** Confirm names on the official pages before an interview.

## Google renamed its AI platform in 2026

You will hear all of these names for the same family of services:

| Name | When |
| --- | --- |
| **Vertex AI** | Until April 2026. Still used by many people, courses and job adverts |
| **Gemini Enterprise Agent Platform** | From April 2026 |
| **Gemini platform** | The newest name in [Google's list of name changes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/vertex-ai-name-changes) |

| Vertex AI name | Newest name in that list |
| --- | --- |
| Vertex AI Pipelines | Pipelines in Gemini |
| Vertex AI Model Registry | Model registry |
| Vertex AI Feature Store | Feature store |
| Vertex AI Training | Managed training |
| Vertex AI Model Monitoring | Model monitoring |
| Vertex AI Model Garden | Model garden |
| Vertex AI Studio | Studio |
| Vertex AI Agent Engine | Agent runtime |
| Vertex AI Vector Search | Vector search in Gemini |

**In an interview, say:** "Vertex AI, which Google has since renamed." It shows that you keep up, and nobody is confused.

## The same jobs on three clouds

| Job | Google Cloud | AWS | Azure |
| --- | --- | --- | --- |
| Train and serve your own model | Gemini platform (was Vertex AI) | SageMaker AI | Azure Machine Learning |
| Use ready LLMs | Gemini platform, Model garden | Bedrock | Microsoft Foundry |
| Ready-made APIs | Document AI, Vision, Speech | Textract, Rekognition, Transcribe | Foundry Tools |
| ML with SQL in the warehouse | BigQuery ML | Redshift ML | |
| Files | Cloud Storage | S3 | Blob Storage |
| Run a container simply | Cloud Run | ECS with Fargate | Container Apps |
| Secrets | Secret Manager | Secrets Manager | Key Vault |

AWS and Azure names follow a [comparison of providers](https://www.codefirst.co.uk/blog/compare-machine-learning-providers/) and general knowledge. Check them before relying on them.

## Which one should you choose?

Go down the list, and stop at the first that works:

1. **A rule or SQL query** solves it. No ML.
2. **A ready-made API** exists, such as reading text from a scan.
3. **An LLM** with a good prompt, or RAG over your documents.
4. **BigQuery ML**, if the data is a table already in BigQuery.
5. **AutoML**, if you need a custom model but have little ML skill.
6. **Custom training**, when quality, control or cost demands it.

"I would start with the simplest option that meets the need" is a strong interview answer.

## BigQuery ML in three statements

Train a model with SQL, without moving the data. Google's [tutorial](https://docs.cloud.google.com/bigquery/docs/create-machine-learning-model) uses the same steps.

```sql
CREATE OR REPLACE MODEL `demo.will_buy`
OPTIONS (model_type = 'logistic_reg', input_label_cols = ['bought']) AS
SELECT bought, visits, country FROM `demo.sessions` WHERE day < '2026-11-01';

SELECT * FROM ML.EVALUATE(MODEL `demo.will_buy`,
  (SELECT bought, visits, country FROM `demo.sessions` WHERE day >= '2026-11-01'));

SELECT * FROM ML.PREDICT(MODEL `demo.will_buy`,
  (SELECT visits, country FROM `demo.new_sessions`));
```

Notice the split **by date**: train on the past, and test on what came later.

## A typical design, and how to explain it

**Task:** predict which orders will arrive late.

```text
Orders -> BigQuery -> pipeline: check data, train, evaluate
                          |
                     model registry -> batch predictions (nightly) -> BigQuery -> dashboard
                          |
                     endpoint or Cloud Run (only if needed live)
                          |
                     monitoring: inputs, predictions, real results -> retrain
```

Say these four things:

1. **Batch first,** because planners need the list each morning, not each second.
2. **Versions** of data and model are stored, so any prediction can be traced.
3. **Drift checks** run on inputs, and accuracy is measured when orders arrive.
4. **Cost and access:** the smallest machine that works, scaled to zero when idle, with one service account for each job.

## Costs that surprise people

- An online endpoint left running after a demo.
- A GPU notebook left on over a weekend.
- BigQuery queries that read every column. Choose columns, and use partitions.
- Moving data between regions, or out of the cloud.
- Long LLM prompts repeated thousands of times.

**Set a budget alert on day one,** and delete test resources. An alert only warns you. It does not stop the spending.

## Security basics

- Give each service only the permissions it needs.
- Use service accounts without downloaded keys where possible.
- Never put keys in code or notebooks.
- Know which country your data is stored in, and whether personal data may be used at all.

## Should you get a certificate?

For a first job, a **deployed project beats a certificate**. If a target company asks for one, Google's Professional Machine Learning Engineer exam covers low-code AI, data and models, scaling prototypes, serving, pipelines and monitoring. It is aimed at people with experience, so start with an associate or foundation exam.

## Interview questions

**When would you use BigQuery ML and not custom training?**  
When the data is already there, the problem is a standard table one, and the team works in SQL.

**Online or batch prediction?**  
Online when the answer is needed in the moment. Batch is cheaper and simpler for everything else.

**How do you keep cloud ML costs down?**  
Batch jobs, scaling to zero, smaller models, cheaper interruptible machines for training that saves progress, and budget alerts.

**How do you avoid being tied to one cloud?**  
Use containers, open formats and standard libraries, and keep your own logic separate. Accept some tie-in when it saves a lot of work.

## Exercises

1. Deploy your API to one cloud. Write down the cost, then delete it.
2. Draw the late-orders design for AWS or Azure.
3. Explain to a non-technical person why batch is enough.

---

[Previous](06-mlops.md) | [All AI pages](README.md) | [Next](08-eight-week-plan.md)
