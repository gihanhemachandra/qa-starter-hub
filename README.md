# QA Starter Hub

**A zero-start path into software QA — for total beginners and career switchers.**
No coding assumed. No "you should already know SQL" nonsense. Start at the roots, grow the trunk, pick a branch.

> Built by a QA beginner, for QA beginners. If this helps you, a ⭐ helps other beginners find it.

**Live interactive version (GitHub Pages):** enable Pages in Settings → Pages → Deploy from branch → `main` / root, then visit `https://gihanhemachandra.github.io/qa-starter-hub/`

---

## The QA Career Tree

```mermaid
flowchart TD
    R["🌱 ROOTS<br/>How the web works · SDLC / STLC<br/>Tester mindset · Curiosity"]
    T["🌳 TRUNK — Intern-ready manual QA<br/>Test cases · Jira bug reports<br/>Severity vs Priority · SQL basics · Git · DevTools"]
    F{"THE FORK<br/>What kind of problems pull you?"}
    A["Automation QA"]
    B["API / Technical QA"]
    C["Performance QA"]
    D["Security QA"]
    E["Manual / Domain Specialist"]
    M["Mobile QA"]
    R --> T --> F
    F --> A & B & C & D & E & M
```

Click a branch guide: [Automation](branches/automation.md) · [API / Technical](branches/api-technical.md) · [Performance](branches/performance.md) · [Security](branches/security.md) · [Manual / Domain](branches/manual-domain.md) · [Mobile](branches/mobile.md)

---

## Start here — in order

| Step | What | Where |
|---|---|---|
| 1 | Learn the core ideas (bug vs failure, severity vs priority, SDLC vs STLC, retest vs regression) | Open the live site (`index.html`) or read the templates below |
| 2 | Practise writing a test case | [practice/test-case-exercise.md](practice/test-case-exercise.md) |
| 3 | Practise filing a bug report | [practice/bug-report-exercise.md](practice/bug-report-exercise.md) |
| 4 | Pick a branch from the tree | [branches/](branches/) |
| 5 | Build your first portfolio (30 days) | See the plan below |

## Templates (copy-paste)

- [Test case template](templates/test-case.md)
- [Bug report template (Jira-ready)](templates/bug-report.md)

## Practise by doing — on GitHub itself

1. Fork this repo
2. Complete an exercise in `practice/` and put your answer in `practice/submissions/<your-username>/`
3. Open a Pull Request
4. A GitHub Action checks your test case automatically (steps, test data, expected result) and tells you what's missing

That check is in `.github/workflows/practice-check.yml` — it is simple on purpose, so beginners can read it.

## Your first portfolio — 30-day targets

- 25+ manual test cases
- A Jira board with 8+ bug reports
- A Postman collection with 10 requests
- An SQL practice sheet with 15 queries
- A small Playwright project with 5–8 tests, on GitHub

One polished project with real test cases and bug reports beats five half-finished repos.

## Who this is for

- Students and fresh graduates looking for a QA intern role
- Career switchers moving into QA from another field
- Anyone told "just learn Selenium" with no idea what comes before it

## Contributing

Beginners welcome — that's the point. See [CONTRIBUTING.md](CONTRIBUTING.md). Good first contributions: fix a typo, improve a lesson explanation, add a practice scenario, translate a template.

## Suggested topics (set these in repo Settings)

`qa` `software-testing` `career-switch` `manual-testing` `test-cases` `beginner-friendly` `playwright` `qa-roadmap`

## License

MIT — see [LICENSE](LICENSE). Use it, fork it, learn from it.
