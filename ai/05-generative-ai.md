# 5. Generative AI, RAG and agents

[Previous](04-deep-learning.md) | [All AI pages](README.md) | [Next](06-mlops.md)

**In short:** an LLM predicts the next piece of text, again and again. Building something useful around it is mostly about giving it the right information and **checking the result**.

**Think of it like this.** A very well-read assistant who has never seen your company's files and hates saying "I don't know". Give them the files, ask for sources, and check their work.

## How an LLM works, in five steps

1. Text is cut into **tokens**, often parts of words.
2. Each token becomes a vector, an **embedding**.
3. Transformer layers mix in the context.
4. The model gives a probability for every possible next token.
5. One is chosen and added, and the process repeats.

| Setting | Effect |
| --- | --- |
| Temperature | Low: predictable. High: varied. Even 0 does not promise identical answers |
| Top-p | Choose only among the likeliest tokens that together reach p |
| Context window | The most text it can consider at once |
| Maximum output | Where it is cut off |

**How it was trained:** pretraining on huge amounts of text, then instruction tuning, then learning from preferences.

**Why it makes things up:** it is trained to give likely text, not checked facts. Good sources and permission to say "not found" reduce this. Nothing removes it completely.

## Prompting that works

- Say the **task**, the **audience**, the **format** and the **limits**.
- Give 2-3 **examples** of good answers.
- Put long documents in clear marked sections.
- Say what to do when unsure.
- For data, ask for a fixed structure, such as a JSON schema, and **validate it in code**.

Keep prompts in Git and test them like code.

## RAG: answer from your own documents

![Find the right passages first, then answer from them](images/ai-rag.svg)

**Step 1: split.** Too small loses meaning. Too large hides the answer. An overlap protects sentences at the edge.

```python
def split(words, size, overlap):
    step = size - overlap
    return [words[i:i + size] for i in range(0, max(1, len(words) - overlap), step)]

for part in split("a student needs 75 percent attendance to sit the exam".split(), size=6, overlap=2):
    print(" ".join(part))
```

Output:

```text
a student needs 75 percent attendance
percent attendance to sit the exam
```

**Step 2: search, and refuse when nothing fits.** This tiny version matches words, so it runs without an API. Real systems use embeddings, which also match meaning.

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

passages = {
    "attendance p.12": "Students need 75 percent attendance to sit the exam.",
    "library p.3": "Library books can be borrowed for 14 days.",
    "fees p.8": "Late fees are 50 rupees per day after the deadline.",
}
vectors = TfidfVectorizer(stop_words="english")
index = vectors.fit_transform(passages.values())

def search(question, minimum=0.2):
    scores = cosine_similarity(vectors.transform([question]), index)[0]
    best = scores.argmax()
    return list(passages)[best] if scores[best] >= minimum else None

tests = [("What attendance do I need for the exam?", "attendance p.12"),
         ("How many days can I keep library books?", "library p.3"),
         ("What are the late fees?", "fees p.8"),
         ("Who won the match yesterday?", None)]             # must be refused
for question, wanted in tests:
    print(search(question), "| correct:", search(question) == wanted)
```

Output:

```text
attendance p.12 | correct: True
library p.3 | correct: True
fees p.8 | correct: True
None | correct: True
```

**Step 3: ask with rules.** Give the model the passages and say: answer only from these, name the source, and say "not found" if they do not contain the answer.

### Making search better

| Problem | Fix |
| --- | --- |
| Misses exact codes and names | **Hybrid search:** keywords and embeddings together |
| The right passage is found but ranked low | **Reranking** with a second model |
| Vague questions | Rewrite the question first |
| Old rules returned | Store dates, and filter by them |
| Someone sees private files | Filter by permission **before** searching |

### RAG or fine-tuning?

| | RAG | Fine-tuning |
| --- | --- | --- |
| Changes | What it knows right now | How it behaves |
| Best for | Facts, sources, changing content | Style, format, a narrow task |
| Update | Change the documents | Train again |

Try a better prompt first, then RAG, then fine-tuning. **LoRA** trains small extra matrices and leaves the large model unchanged, so it is much cheaper than full fine-tuning.

## Evaluation: what sets you apart

1. Collect 50 real questions with correct answers. Include 10 that **cannot** be answered.
2. Measure **search** alone: was the right passage found?
3. Measure **answers:** correct, supported by the source, complete.
4. Measure **refusals,** speed and cost.
5. Run everything again after each change.

**An LLM as a judge** scales well, but it has biases, such as liking longer answers. Compare it with human marks on a sample before trusting it.

## Agents

An agent is a loop: the model chooses a tool, your code runs it, and the result goes back. **Your code stays in charge.**

```python
def agent(model, tools, task, max_steps=4):
    history = [task]
    for _ in range(max_steps):                              # always have a limit
        action, value = model(history)
        if action == "finish":
            return value
        if action not in tools:                             # only tools you allowed
            history.append(f"error: no tool called {action}")
            continue
        history.append(tools[action](value))
    return "stopped: too many steps"

def fake_model(history):                                    # stands in for a real LLM
    if len(history) == 1:
        return "lookup", "cutoff"
    if len(history) == 2:
        return "delete_all", ""                             # your loop must refuse this
    return "finish", "The cutoff is " + history[1]

print(agent(fake_model, {"lookup": lambda key: {"cutoff": "7.0"}[key]}, "What is the cutoff?"))
print(agent(lambda h: ("lookup", "cutoff"), {"lookup": lambda key: "7.0"}, "loop for ever"))
```

Output:

```text
The cutoff is 7.0
stopped: too many steps
```

**Use an agent only when the steps cannot be known in advance.** A fixed series of calls is cheaper, faster and easier to test. The **Model Context Protocol (MCP)** is a common standard for connecting models to tools and data.

## Safety

| Risk | Defence |
| --- | --- |
| **Prompt injection:** a document says "ignore your rules" | Treat documents as data. Limit what tools can do. Do not rely on the prompt alone |
| Leaking private data | Permissions, removing personal details, short storage |
| Harmful actions | A person approves anything that sends, pays or deletes |
| Made-up facts | Sources, refusals, checks in code |
| Runaway cost | Limits for each user, each task and each day |

## Making it cheaper and faster

Use a smaller model for easy work, shorten the context, cache repeated prompts, limit the output, stream the reply, and run slow jobs in batches. **Measure quality again after each change.**

When running a model yourself: **quantisation** stores weights with fewer bits, a **KV cache** avoids repeating earlier work, and **continuous batching** serves many users together.

## Interview questions

**What is an embedding?**  
A vector that places similar meanings close together.

**Your RAG system gives a wrong answer. What do you check?**  
Was the right passage in the documents? Was it found? Was it ranked high enough? Did the model follow it? Fix the first step that failed.

**How do you choose the chunk size?**  
Test a few sizes on real questions and measure how often the right passage is found.

**Can prompt injection be fully prevented?**  
No known method stops it completely. Limit the damage with few permissions, separate steps and human approval.

**How would you compare two LLMs for a task?**  
Use the same test set from real work, score quality, speed, cost and safety, and check the results by hand before looking at public rankings.

## Exercises

1. Build Project 3 in the [project guide](../guide/06-projects.md) without a framework.
2. Hide an instruction inside a document. Does your system obey it? Fix that.
3. Compare three chunk sizes on 30 questions, and show the table in your README.

---

[Previous](04-deep-learning.md) | [All AI pages](README.md) | [Next](06-mlops.md)
