# Contributing

Corrections, clearer explanations and better examples are welcome.

1. Create a branch and make one kind of change.
2. If you change a solution, change it in `code/` **and** on its page in `dsa/`.
3. If you change a sample in `languages/` or `ai/`, update the output block under it.
4. Run the checks:

   ```bash
   python3 code/dsa_solutions.py
   java code/DsaSolutions.java
   python3 tools/check.py
   python3 tools/check_samples.py    # needs JDK 25, Node.js, g++ and ai/requirements.txt
   ```

5. Open a pull request that says what changed and why.

By contributing, you agree that your code is shared under the [MIT Licence](LICENSE), and your text and diagrams under [CC BY 4.0](LICENSE-CONTENT.md).

## House rules

- **For every college.** Keep the guide useful to all students. Do not add pages about one institution.
- **Plain words.** Write for someone meeting the idea for the first time.
- **Your own words.** Link to problems and articles. Do not paste problem statements, paid content or leaked test questions.
- **Sources for facts.** Hiring dates, pay and test patterns need a link and the date you checked it. They belong in `hiring-notes/`, not in `guide/`.
- **No personal data.** Never commit names, phone numbers, resumes or trackers. Keep yours in `my/`, which Git ignores.
