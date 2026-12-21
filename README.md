# Deutsch Lernatelier

A paper-first German learning project for a private family pilot in German-speaking Valais, first year of Orientierungsschule, Niveau I. Learners read and write by hand, confirm what the system read, then practise corrections on paper. The test of progress is independent use in a new sentence several days later.

**Project stage** — Requirements and static designs. The Django application, offline sync and grading services remain to be built. All displayed marks are illustrative.

| Start here | What to review |
|---|---|
| [Delivery plan](docs/plan.md) | First build, engineering boundaries, acceptance tests and open decisions |
| [Screen catalogue](design/README.md) | 13 screenshots with 26 stories, acceptance criteria and HTML sources |
| [PRD v2.0](docs/prd.md) | Curriculum, pilot passage, private marking guides, API contracts and release gates |
| [Illustrated stories](docs/stories.docx) | Original Word document |

## Review locally

Open `design/01.html` in a browser. Each numbered HTML file is a standalone screen. Open 03, 04 and 09 for the paper materials. The ZIP has been unpacked into matching HTML and JPEG files.

Run `python3 tools/catalog.py --check` from the repository root with Python 3.9+ to verify catalogue freshness, asset presence and the lesson task IDs and points. To refresh the catalogue after editing the Word document in its existing format, run `python3 tools/catalog.py` and review the diff.

Keep this repository restricted to project reviewers if scoring keys must remain private. Serve only learner-safe material to students. Keep real scans, recordings, credentials and household data out of Git.
