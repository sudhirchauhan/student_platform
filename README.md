# Deutsch Lernatelier

A paper-first German learning project for a private family pilot in German-speaking Valais, first year of Orientierungsschule, Niveau I. Learners read and write by hand, confirm what the system read, then practise corrections on paper. The test of progress is independent use in a new sentence several days later.

## Run the first lesson

Local Django prototype for synthetic work only. Requires Python 3.12. From the repository root run the following in Bash.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY=$(openssl rand -hex 32)
python manage.py migrate
python manage.py family
python manage.py runserver
```

Create one guardian and one learner with the interactive family command. Visit http://127.0.0.1:8000/ as the guardian to assign the lesson. Use another browser profile for the learner. Print the two A4 pages, then upload one JPEG or PNG containing R2, W2 and G2. The guardian confirms a literal transcript and checks criteria. The learner can print feedback and submit a new attempt. Changes to marks require a reason.

Run `python manage.py test` in the same shell. In a new shell activate the environment and set the secret again. Rotating it invalidates sessions. The local SQLite database contains private images and answers. Keep it out of Git. This prototype has no automatic deletion, provider integration, offline sync or production deployment configuration. All transcription and scoring decisions are manual.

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
