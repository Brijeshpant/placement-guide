# Placement preparation guide

A free, practical plan for students and recent graduates in India who want a first job in **software engineering or AI**. It suits B.Tech, BE, BCA, MCA and similar degrees, and anyone with basic programming.

It covers what to learn, what to build and how to apply, week by week.

## Start here

```bash
python3 tools/start.py    # starts next Monday; add --start YYYY-MM-DD to choose
```

This creates private trackers in `my/`, which Git ignores. Then:

- [ ] Fill in `my/profile.md` (20 minutes)
- [ ] Read the [roadmap](guide/01-roadmap.md) and choose your version of the plan
- [ ] Study [your first DSA topic](dsa/01-complexity.md)
- [ ] Write version 1 of your [resume](guide/07-resume.md)
- [ ] Send your first 10 [applications](guide/09-internships.md)

No Python yet? Copy the files from `templates/` into a new folder called `my/`.

## Two ways to read it

- **On GitHub:** follow the links below. Topic pages have Previous and Next links.
- **As a website:** [open the guide](https://brijeshpant.github.io/placement-guide/). It adds a menu, search and progress marks.
- **Offline:** run `python3 tools/build_site.py` (needs [pandoc](https://pandoc.org/installing.html)) and open `placement-guide.html`.

## Choose your path

| You are | Begin with |
| --- | --- |
| In third year, with time to prepare | [Full nine-month plan](guide/01-roadmap.md) |
| In final year, or already graduated | [12-week version](guide/01-roadmap.md#12-week-version) |
| New to programming | [Python, page 1](languages/python/01-first-steps.md) |
| Learning or refreshing Java | [Java 25 in depth](languages/java/README.md) |
| Good at coding, new to AI | [AI in depth](ai/README.md), then [Project 3](guide/06-projects.md) |
| Facing an AI interview soon | [100 AI questions](ai/09-100-questions.md) |
| Failing online tests | [DSA topics](dsa/README.md) and [aptitude](guide/12-aptitude-communication.md) |
| Getting no replies | [Resume](guide/07-resume.md) and [off-campus strategy](guide/11-off-campus.md) |

## DSA, explained with pictures

[![The window slides right and drops letters only when one repeats](dsa/images/05-sliding-window.svg)](dsa/05-sliding-window.md)

[Eighteen topic pages](dsa/README.md), each with a simple explanation, a worked picture, tested Python and Java code, and practice problems with hidden approaches.

## Languages, explained with runnable samples

[Python and Java 25](languages/README.md), from the first program to concurrency and testing. Each page has samples with checked outputs, common mistakes, interview questions and exercises.

## Everything in this repository

| Part | What it covers |
| --- | --- |
| [1. Roadmap](guide/01-roadmap.md) | Career tracks, weekly plan, checkpoints |
| [2. DSA](dsa/README.md) | 18 topics and 119 problems |
| [3. Programming](guide/03-programming.md) | Choosing a language, habits, exercises, self-tests |
| [Languages](languages/README.md) | Python (9 pages), Java 25 (15 pages), and moving to C++ or JavaScript |
| [4. CS fundamentals](guide/04-cs-fundamentals.md) | SQL, operating systems, networks, design, Git, Linux |
| [5. AI and ML](guide/05-ai-ml.md) | How much AI you need, and practice assignments |
| [AI in depth](ai/README.md) | Nine pages from maths to MLOps and cloud, an 8-week plan, 100 questions |
| [6. Projects](guide/06-projects.md) | Four project plans, with designs and interview questions |
| [7. Resume](guide/07-resume.md) | SDE and AI/ML templates |
| [8. LinkedIn and GitHub](guide/08-linkedin-github.md) | Profiles, 30-day plan, message templates |
| [9. Internships](guide/09-internships.md) | Where and how to apply, avoiding scams |
| [10. On campus](guide/10-on-campus.md) | Each round, and how companies differ |
| [11. Off campus](guide/11-off-campus.md) | Target companies, referrals, monthly numbers |
| [12. Aptitude and communication](guide/12-aptitude-communication.md) | Practice questions, group discussion, interviews |
| [Hiring notes](hiring-notes/README.md) | Dated facts about openings, tests and pay |
| [Code](code/) | Tested solutions and SQL practice |

## How far to trust it

- **Tested:** the code in `code/`, and every sample in `languages/` and `ai/` that shows an output, run on every push.
- **Dated:** hiring notes and the [cloud page](ai/07-cloud-ai.md) go out of date. Confirm on official pages.
- **Advice:** role ratings, targets and company lists are general guidance, not current openings or guarantees.

Found a mistake? See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Made by [CodewithB](https://www.youtube.com/@CodewithB). Code is under the [MIT Licence](LICENSE). Text and diagrams are under [CC BY 4.0](LICENSE-CONTENT.md): reuse them freely, with credit.
