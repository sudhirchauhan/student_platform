# Lernatelier

A paper-first German learning project for a private family pilot in German-speaking Valais, first year of Orientierungsschule, Niveau I. Learners read and write by hand, confirm what the system read, then practise corrections on paper. The test of progress is independent use in a new sentence several days later.

## Lesson catalogue

Guardians assign lessons independently. Learners search assigned titles and subjects, print the worksheet, check the photo preview and return for feedback. German is the interface language. The included examples cover German, French and maths.

To add a lesson, copy [the French example](lessons/marche.json) into `lessons/<unique-slug>.json` and restart the app. Use lowercase ASCII letters, digits and hyphens for filenames. Set the title, subject, language tag, passage paragraphs, questions and private criteria. Each uppercase question ID starts with a letter and maps to a list of one-point criteria. Keep answers short enough for one photo. Run `python manage.py check` and inspect the A4 layout before assigning.

Assignments store a snapshot. Changes affect future assignments only. Give a revised edition a new filename to offer it to the same family. The old pilot remains available under `rucksack`.

## Render deployment

Use [the Render Blueprint](https://dashboard.render.com/blueprint/new?repo=https://github.com/sudhirchauhan/student_platform) with access to this repository. Review plan availability before applying. The blueprint requests a free Frankfurt web service and free PostgreSQL database. Free databases expire. Use synthetic examples only.

On first start, the app migrates the database and creates **eltern** (guardian) and **kind** (learner) using separate generated passwords. Retrieve GUARDIAN_PASSWORD and LEARNER_PASSWORD privately from the web service environment. They only initialize an empty installation. Changing them later does not reset existing accounts. Keep DJANGO_SECRET_KEY stable. Check /login/ after deployment.

## Run locally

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

Create one guardian and one learner with the interactive family command. Visit http://127.0.0.1:8000/ as the guardian to assign the lesson. Use another browser profile for the learner. Print the two A4 pages, then submit one JPEG or PNG, typed answers, or both. Typed answers take precedence. The guardian transcribes any remaining answers and checks criteria. Learners can opt into browser-local text drafts on private devices. Drafts survive logout and are cleared when the learner views the submission receipt or disables saving. Photos are never stored in drafts. Sending requires a connection. The learner can print feedback and submit a new attempt. Changes to marks require a reason.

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
