# 4. Computer science fundamentals

**Priority order for freshers:** SQL and DBMS, OOP, operating systems, networks, Git, REST, then basic system design.

## DBMS and SQL

### Key ideas

- **Primary key** identifies a row. **Foreign key** points to a row in another table.
- **Normalisation** removes repeated data. 1NF: one value per cell. 2NF: every column depends on the whole key. 3NF: columns depend on the key and nothing else.
- **ACID:** atomic (all or nothing), consistent (rules hold), isolated (transactions do not disturb each other), durable (saved data survives a crash).
- **Index:** a sorted structure, usually a B-tree, that finds rows without scanning the table. It speeds up reads and slows down writes.
- **Isolation problems:** dirty read (seeing unsaved data), non-repeatable read (a row changes between reads), phantom read (new rows appear).

### SQL order of execution

`FROM` and `JOIN`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `ORDER BY`, `LIMIT`. This is why `WHERE` cannot use an aggregate such as `SUM`, but `HAVING` can.

### Practice

[`code/sql_practice.sql`](../code/sql_practice.sql) has sample tables and 10 questions with tested answers: joins, second highest salary, top earner per department, running totals and `LAG`.

Then write these yourself on the same tables:

1. The third highest salary, without `LIMIT`.
2. Each person's best month by sales.
3. Employees who joined in the same year as their manager.
4. Each department's share of total salary, as a percentage.
5. Delete duplicate rows but keep the lowest `id`.

### Questions

1. **`WHERE` or `HAVING`?** `WHERE` filters rows before grouping. `HAVING` filters groups.
2. **`DELETE`, `TRUNCATE` or `DROP`?** Remove chosen rows, empty the table, or remove the table itself.
3. **`RANK` or `DENSE_RANK`?** After a tie, `RANK` skips numbers and `DENSE_RANK` does not.
4. **Why might an index not be used?** The table is small, most rows match, or a function wraps the column.
5. **SQL or NoSQL?** SQL for related data and transactions. NoSQL for flexible shape or very large scale with simple lookups.
6. **What is wrong with `NOT IN` and NULLs?** If the list contains a NULL, no rows are returned. Use `NOT EXISTS`.

## Operating systems

| Topic | What to be able to say |
| --- | --- |
| Process and thread | A process has its own memory. Threads share their process's memory |
| Context switch | Saving one task's state and loading another's. It costs time |
| Scheduling | FCFS, shortest job first, round robin, priority. Round robin is fair, and depends on the time slice |
| Deadlock | Needs four conditions together: mutual exclusion, hold and wait, no pre-emption, circular wait. Break any one |
| Mutex and semaphore | A mutex lets one holder in. A semaphore lets N in |
| Virtual memory | Gives each process its own address space. Pages move between RAM and disk |
| Page fault and thrashing | A needed page is not in RAM. Thrashing is when the system mostly swaps pages |

**Practise explaining:** the producer-consumer problem, LRU page replacement, and what happens when you run a program.

## Computer networks

**What happens when you open a website?** Learn this answer well:

1. DNS turns the name into an IP address.
2. The browser opens a connection. TCP uses a three-way handshake: SYN, SYN-ACK, ACK.
3. TLS agrees on encryption and checks the site's certificate.
4. The browser sends an HTTP request.
5. A load balancer passes it to a server, which may use a cache or database.
6. The browser receives the response and draws the page.

| Topic | Short answer |
| --- | --- |
| TCP or UDP | TCP is reliable and ordered. UDP is lighter, with no delivery guarantee, for calls and games |
| HTTP or HTTPS | HTTPS is HTTP inside an encrypted TLS connection |
| Status codes | 200 OK, 201 created, 301 moved, 400 bad request, 401 not signed in, 403 not allowed, 404 not found, 429 too many requests, 500 server error |
| OSI layers | Physical, data link, network, transport, session, presentation, application |
| Cookie or token | A cookie is stored and sent by the browser. A token is often sent in a header |

## REST APIs

| Method | Use | Safe to repeat? |
| --- | --- | --- |
| GET | Read | Yes |
| POST | Create | No, unless you add an idempotency key |
| PUT | Replace | Yes |
| PATCH | Change part | Depends on the design |
| DELETE | Remove | Yes |

Good habits: nouns in URLs (`/drives/42/applications`), correct status codes, validation, page limits on lists, a version such as `/v1`, and errors that say what to fix.

## Object-oriented design

**Method:** list the nouns (classes), the verbs (methods), what may change later, then draw the relationships.

**Practise:** parking lot, library system, Splitwise, tic-tac-toe, elevator.

**Patterns worth knowing:** Strategy (swap an algorithm), Factory (create objects in one place), Observer (notify listeners), Singleton (one instance, and why it makes testing harder).

## Basic system design

Freshers need a sensible outline, not a perfect answer.

1. Ask what it must do and how many people use it.
2. List the main APIs and the data to store.
3. Draw client, server and database.
4. Find the slowest part and fix it.
5. Say what you gave up.

| Tool | Use it when | Cost |
| --- | --- | --- |
| Cache | The same data is read often | Data can be out of date |
| Load balancer | One server is not enough | Servers must not keep user state |
| Queue | Work can happen later | More parts to run |
| Read replica | Reads are far more than writes | Copies lag slightly |
| Sharding | One database cannot hold it all | Queries across shards are hard |

**Practise:** URL shortener, rate limiter, notification service, file sharing.

## Software engineering

- **Agile:** short cycles with regular feedback. Know sprint, backlog, stand-up and retrospective.
- **Testing:** many fast unit tests, fewer integration tests, very few end-to-end tests.
- **CI/CD:** every push is built and tested automatically, then released in small steps.
- **Code review:** checks correctness, clarity and tests. Expect to be asked how you handle feedback.

## Git

```bash
git switch -c add-reminders      # new branch
git add -p                       # choose changes piece by piece
git commit -m "Send reminder 24 hours before a drive closes"
git push -u origin add-reminders
git log --oneline --graph
git revert <commit>              # undo safely on a shared branch
```

- **Merge or rebase?** Merge keeps history as it happened. Rebase gives a straight line but rewrites commits, so avoid it on shared branches.
- **Committed a secret?** Cancel the secret first. Deleting the file is not enough, because it stays in history.

## Linux

```bash
grep -rn "ERROR" logs/                     # find text in files
tail -f app.log                            # watch a log live
ps aux | grep python                       # find a process
kill <pid>                                 # ask it to stop
chmod 640 config.env                       # owner writes, group reads
df -h; du -sh *                            # disk space
curl -i http://localhost:8000/health       # test an API
sort access.log | uniq -c | sort -rn | head  # most repeated lines
```

## Self-test: explain each aloud in 60 seconds

1. What happens when you open a website?
2. Process compared with thread, with an example.
3. The four deadlock conditions.
4. How an index speeds up a query, and what it costs.
5. ACID, using a money transfer.
6. Why POST is not safe to repeat.
7. When you would add a cache.
8. How you would undo a bad commit on a shared branch.
