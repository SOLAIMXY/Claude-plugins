# Contributing

Issues and pull requests are welcome.

- Skills live in `5ddm/skills/<name>/SKILL.md` and need `name` and `description` frontmatter.
- Keep the honesty rules: no consciousness claims, no invented validation of the paper.
- Memory code is stdlib-only Python. Run the tests before a PR:

```bash
cd 5ddm && python3 -m unittest tests.test_5ddm
claude plugin validate .
```
- Do not add anything that stores secrets or sensitive personal data.
