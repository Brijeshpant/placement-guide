# 6. Project portfolio

Build **Projects 2 and 3 properly** first. Project 1 is small. Project 4 is optional and comes last. Two finished projects beat four half-done ones.

These ideas come from problems around any college or city, with real users nearby. **Change them to fit yours**: your college's rules, your city's air, your area's complaints. If many people copy a project unchanged, it stops helping any of them.

| # | Project | Type | Weeks | Shows |
| --- | --- | --- | --- | --- |
| 1 | Placement drive tracker | Software | 4, part-time | APIs, database, tests |
| 2 | Next-day air quality forecast | Machine learning | 6 | Honest evaluation, deployment |
| 3 | College rulebook assistant | Generative AI | 8, with an exam break | RAG, sources, testing |
| 4 | Civic complaint sorter | Deep learning and integration | 8 | Images, mixed language, human review |

## Rules for every project

- Write the README before the code, then keep it true.
- Measure a baseline first. Report results honestly, including poor ones.
- Commit in small steps from day one. One giant commit looks copied.
- Use AI tools for speed, but be able to explain and change every line.
- Never put secrets or personal data in Git.

### Repository layout

```text
project-name/
  README.md            problem, demo link, design, results, limits
  app/                 application code
  tests/               automated tests
  data/README.md       where data comes from (no large files in Git)
  docs/decisions.md    choices made and why
  .env.example         names of settings, no real values
  Dockerfile
  .github/workflows/test.yml
```

### Demo requirements

A live link, three screenshots, and a 60-90 second video showing the main flow and one failure handled well.

---

## Project 1: Placement drive tracker

**Problem.** Drive notices arrive by email and chat. Students miss deadlines or apply when they are not eligible.

**Users.** Your own classmates. Aim for 10 real users.

**What it does.** Store drives, check eligibility against a student's CGPA, branch and backlogs, show deadlines, and send a reminder 24 hours before closing.

**Architecture.** Web page, FastAPI service, PostgreSQL. A scheduled job finds drives closing soon and sends emails.

**Stack.** Python, FastAPI, PostgreSQL, SQLAlchemy, pytest, Docker, a simple HTML front end.

**Database**

| Table | Main columns |
| --- | --- |
| `students` | id, email (unique), branch, cgpa, active_backlogs, grad_year |
| `drives` | id, company, role, min_cgpa, max_backlogs, closes_at, link |
| `drive_branches` | drive_id, branch |
| `applications` | id, student_id, drive_id, status, applied_at; unique (student_id, drive_id) |
| `reminders` | id, student_id, drive_id, sent_at; unique (student_id, drive_id) |

**API**

| Method and path | Purpose |
| --- | --- |
| `POST /v1/drives` | Add a drive (admin only) |
| `GET /v1/drives?eligible=true` | List drives, with the reason if not eligible |
| `POST /v1/drives/{id}/applications` | Apply once. A repeat returns 409 |
| `PATCH /v1/applications/{id}` | Change status |

**Milestones.** Week 1: tables and drive API. Week 2: eligibility rules with tests. Week 3: login and web page. Week 4: reminders, deployment, first users.

**Testing.** Unit tests for each eligibility rule at its limit (CGPA exactly 7.0). API tests for duplicates and wrong permissions. A test that a reminder is never sent twice.

**Deployment.** One container and a managed PostgreSQL database. Check current free-tier limits before choosing a host.

**Interview questions**

1. How do you stop two applications when someone double-clicks? *(A unique constraint, not only a check in code.)*
2. What if the reminder job crashes halfway?
3. How do you store times? *(UTC, shown in local time.)*
4. What would change for 50,000 students?

---

## Project 2: Next-day air quality forecast

**Problem.** People in many Indian cities plan outdoor activity around pollution. Can tomorrow's average PM2.5 in your city be predicted usefully?

**Why it is different.** Most student versions split the data randomly, which leaks the future. This one tests only on later dates and must beat a simple rule: "tomorrow equals today".

**Data.** Public air quality readings, such as [CPCB](https://cpcb.nic.in/) or [OpenAQ](https://openaq.org/), plus weather history. Check the terms and gaps in coverage before starting.

**Architecture.** Daily fetch job, cleaning step, feature table, trained model file, FastAPI endpoint, small chart page.

**Stack.** Python, Pandas, Scikit-learn, a gradient boosting library, FastAPI, Docker, GitHub Actions.

**Storage**

| Table | Main columns |
| --- | --- |
| `readings` | station, measured_at, pm25, source |
| `daily_features` | date, pm25_mean, lag_1, lag_7, wind, humidity, month |
| `predictions` | for_date, made_at, model_version, predicted, actual |

**API.** `GET /v1/forecast?date=` returns the prediction, a likely range and the model version. `GET /v1/accuracy` returns recent error against the baseline.

**Milestones.** Week 1: collect data and write down its problems. Week 2: baseline and time-based split. Week 3: features and first model. Week 4: compare models and study errors. Week 5: API and page. Week 6: daily job, tests, README.

**Testing.** No feature uses data from after the prediction time. Missing days are handled. The API rejects bad dates.

**Report in the README.** MAE for the baseline and the model, on the same test months, plus the worst five days and why. If the model does not beat the baseline, say so and explain.

**Deployment.** The API and page as one container. A scheduled workflow runs daily.

**Interview questions**

1. Why not use a random split?
2. Which feature mattered most, and how do you know?
3. What happens on unusual days, such as Diwali or during crop burning?
4. How would you notice that the model is getting worse?

---

## Project 3: College rulebook assistant

**Problem.** Rules on attendance, credits and exams sit in long PDFs. Students ask seniors and get wrong answers.

**What it does.** Answers from official documents, shows the page used, and says "not found" when the documents do not cover it.

**Why it is different.** The value is in the testing: 50 checked questions and published scores. Most student chatbots have none.

**Data.** Public documents from your college website. Label the tool as unofficial and link to the source page.

**Architecture**

```text
PDFs -> clean and split (keep page numbers) -> embeddings -> PostgreSQL + pgvector
Question -> keyword search + vector search -> best passages -> LLM -> answer + pages
                                                    \-> nothing relevant -> "not found"
```

**Stack.** Python, FastAPI, PostgreSQL with pgvector, an embedding model from Hugging Face, any LLM API or a local model, pytest. No framework in version 1.

**Database**

| Table | Main columns |
| --- | --- |
| `documents` | id, title, url, academic_year |
| `passages` | id, document_id, page, text, embedding |
| `questions` | id, text, answer, passage_ids, found, latency_ms, created_at |
| `feedback` | question_id, helpful, comment |

**API.** `POST /v1/ask` returns the answer, sources and a `found` flag. `POST /v1/feedback` stores a rating.

**Milestones.** Week 1: collect and split documents. Week 2: write 50 test questions, 10 of them unanswerable. Weeks 3-4: search, then measure hit rate. Week 5: answers with sources. Week 6: refusals and prompt-injection tests. Week 7: page and deployment. Week 8: improve one weakness and record before and after.

**Testing.** Retrieval hit rate, correct answers, correct refusals, speed, cost per question. Rerun the 50 questions after every change.

**Deployment.** One container plus the database. Add a daily spending limit and a request limit per user.

**Interview questions**

1. How did you choose the passage size? What else did you try?
2. Show me a wrong answer. Was it search or the model?
3. Two documents disagree. What happens? *(Prefer the newer academic year, and show both.)*
4. How do you stop a document from giving the model instructions?
5. How would you halve the cost?

---

## Project 4: Civic complaint sorter

**Problem.** Complaints about potholes, garbage and streetlights arrive as photos and mixed Hindi-English text. Sorting them by hand is slow, and duplicates are common.

**What it does.** Suggests a category from photo and text, finds likely duplicates nearby, and sends uncertain cases to a person.

**Architecture.** Upload API, storage for photos, a queue, a worker that runs both models, a database, and a review page.

**Stack.** PyTorch with a pretrained image model, a multilingual embedding model, FastAPI, Redis queue, PostgreSQL, Docker.

**Database.** `complaints` (text, photo_key, lat, lon, created_at), `predictions` (category, confidence, model_version), `reviews` (final_category, reviewer), `duplicates` (complaint_id, matches_id, score).

**API.** `POST /v1/complaints` returns 202 and an id. `GET /v1/complaints/{id}` returns status and suggestion. `POST /v1/complaints/{id}/review` records the final category.

**Milestones.** Weeks 1-2: collect and label about 300 photos per category, taken by you or openly licensed. Week 3: image baseline. Week 4: text model. Week 5: combine them. Week 6: queue and review page. Week 7: duplicates. Week 8: tests, deployment, write-up.

**Testing.** Precision and recall per category, night photos as a separate group, text in English, Hindi and mixed. Check that a failed job is retried without a double entry.

**Privacy.** Remove location data from stored photos, blur faces and number plates, and delete on request.

**Deployment.** Separate containers for API and worker. Run the models on CPU first and measure the time.

**Interview questions**

1. Why use a queue instead of processing in the request?
2. How did you choose the confidence limit for human review?
3. Where does the model fail most?
4. How do reviewers' corrections improve the next version?

---

## README template

```markdown
# Project name
One sentence: who it helps and how.

**Demo:** link | **Video:** link

## Problem
## How it works        (one diagram)
## Results             (baseline and yours, on the same test data)
## Run it locally      (three commands or fewer)
## Design decisions    (choice, alternative, reason)
## Known limits
## What I would do next
```

## The two-minute explanation

1. The problem and who has it (15 seconds).
2. What you built, following one request from start to end (40 seconds).
3. The hardest part, and how you solved it (35 seconds).
4. The result, with a number compared with the baseline (15 seconds).
5. What you would change (15 seconds).
