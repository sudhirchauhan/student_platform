# Lernatelier

Learners may type some or all answers. Typed entries take precedence over submitted files and OCR. Opt-in text drafts persist on the device across logout until disabled or the submission receipt is opened. Files and OCR are excluded. Sending requires a connection.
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

Create one guardian and one learner with the interactive family command. Visit http://127.0.0.1:8000/ as the guardian to assign the lesson. Use another browser profile for the learner. Print the two A4 pages, then upload a searchable PDF, JPEG or PNG containing all answers. The guardian confirms a literal transcript and checks criteria. The learner can print feedback and submit a new attempt. Changes to marks require a reason.

Run `python manage.py test` in the same shell. In a new shell activate the environment and set the secret again. Rotating it invalidates sessions. The local SQLite database contains private images and answers. Keep it out of Git. This prototype has no automatic deletion, provider integration, offline sync or production deployment configuration. Guardians confirm transcripts and make all scoring decisions.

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

## Testing supplied OCR

Use [the synthetic PDF](atelier/fixtures/answers.pdf) with the German lesson. The app reads a supplied PDF text layer or accepts pasted OCR alongside the scan. Pasted text takes precedence. No OCR service is called. Label each answer on a new line with the worksheet ID followed by a colon. Repeated or missing labels require manual entry. Guardians compare the original extracted text with the rendered pages and confirm the answers before grading.

The free Render test service uses temporary SQLite storage because the workspace already uses its free PostgreSQL allowance. Use synthetic data only. The service can lose all work on restart. The separate Blueprint above describes a PostgreSQL deployment.

### PDF viewer

The learner preview and household review use locally served Mozilla PDF.js (pdfjs-dist 5.4.624, Apache 2.0, files and licenses under public/pdfjs). Upload up to 12 pages and 8 MB. Use the arrows to navigate, + and − to zoom, and ↻ to rotate the view. The viewer keeps the original PDF unchanged. PDFs from before this update only have a JPEG preview stored. New PDFs retain all pages and any embedded metadata, so use synthetic samples. PDFium still extracts the text layer server-side.

## Private parent guides

The three English Detektiv-Akademie resources in `private/` are encrypted with Fernet. Configure `PARENT_GUIDE_KEY` through the deployment secret manager. Preserve this key when migrating services. Without it, manual scoring remains available. Never commit the plaintext guide or the key. Guardian accounts can open the assigned lesson's English PDF and see the marking notes after transcript confirmation. Feedback entered by guardians is visible to learners. Close private PDF tabs before sharing a device.
