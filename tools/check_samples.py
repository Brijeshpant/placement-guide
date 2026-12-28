"""Run every sample in languages/ and ai/ that has an "Output:" block, and compare the result.

    python3 tools/check_samples.py            # all languages found on this computer
    python3 tools/check_samples.py python     # one language

Needs Python 3.11+, JDK 25+, Node.js, g++, and the packages in ai/requirements.txt. Missing tools are skipped,
unless you add --strict, which the automatic checks use.
"""
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = re.compile(r"```(python|java|javascript|cpp)\n((?:(?!```).)*)```\n\nOutput:\n\n```text\n(.*?)```", re.S)
FILES = {"python": "sample.py", "java": "Main.java", "javascript": "sample.mjs", "cpp": "sample.cpp"}


def java_is_new_enough():
    if not shutil.which("java"):
        return False
    text = subprocess.run(["java", "-version"], capture_output=True, text=True).stderr
    match = re.search(r'version "(\d+)', text)
    return bool(match) and int(match[1]) >= 25


def run(language, code):
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder, FILES[language])
        file.write_text(code, encoding="utf-8")
        command = {"python": [sys.executable, file], "java": ["java", file],
                   "javascript": ["node", file], "cpp": [Path(folder, "sample")]}[language]
        if language == "cpp":
            built = subprocess.run(["g++", "-std=c++17", "-o", command[0], file], capture_output=True, text=True)
            if built.returncode:
                return built.stderr
        done = subprocess.run(command, capture_output=True, text=True, cwd=folder, timeout=300)
        return done.stdout if done.returncode == 0 else done.stderr


def main():
    wanted = [a for a in sys.argv[1:] if a in FILES] or list(FILES)
    ready = {"python": sys.version_info >= (3, 11), "java": java_is_new_enough(),
             "javascript": bool(shutil.which("node")), "cpp": bool(shutil.which("g++"))}
    folders = ["languages", "ai"]
    missing = [language for language in wanted if not ready[language]]
    if "python" in wanted and not all(importlib.util.find_spec(m) for m in ("numpy", "sklearn", "torch")):
        folders.remove("ai")
        missing.append("ai")
    for language in missing:
        print("skipped", language, "(tool or package missing, or too old)")

    samples = [(page, *m.groups()) for folder in folders for page in sorted((ROOT / folder).rglob("*.md"))
               for m in SAMPLE.finditer(page.read_text(encoding="utf-8"))
               if m[1] in wanted and ready[m[1]]]
    failed = 0
    with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        for (page, _, code, expected), actual in zip(samples, pool.map(lambda s: run(s[1], s[2]), samples)):
            if actual.rstrip() != expected.rstrip():
                failed += 1
                print(f"\n{page.relative_to(ROOT)}: {code.strip().splitlines()[0]}\nexpected:\n{expected}\nactual:\n{actual}")
    print(f"{len(samples) - failed} of {len(samples)} samples passed")
    return bool(failed or (missing and "--strict" in sys.argv))


if __name__ == "__main__":
    sys.exit(main())
