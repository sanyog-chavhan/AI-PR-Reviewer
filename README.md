# AI Pull Request Reviewer

A GitHub Action that reviews pull requests with Claude. It reads the changes in a PR,
looks for bugs, security issues and missing tests, and leaves comments on the exact lines.
If it finds a high-severity issue, the check fails so the PR can't be merged until someone looks at it.

> **Status:** work in progress.

## How it will work

1. A pull request is opened or updated
2. The action fetches the diff and works out which lines changed
3. Claude reviews the changes and returns structured comments (file, line, severity, category, message)
4. The comments are validated against a Pydantic schema, then posted as inline review comments
5. High-severity findings fail the check

## Tech stack

Python 3.11+, Anthropic API (Claude), Pydantic, PyGithub, unidiff, pytest, Ruff, GitHub Actions

## Running locally

```bash
git clone https://github.com/sanyog-chavhan/AI-PR-Reviewer.git
cd AI-PR-Reviewer
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
pytest -v
```

## License

MIT