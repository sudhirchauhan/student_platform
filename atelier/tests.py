from io import BytesIO
from PIL import Image
from django.contrib.auth.models import User
from django.test import TestCase
from .models import Family, Attempt


class LessonTests(TestCase):
    def setUp(self):
        self.parent, self.child, self.other, self.second = [
            User.objects.create_user(n) for n in ("p", "c", "q", "d")
        ]
        Family.objects.create(guardian=self.parent, learner=self.child)
        Family.objects.create(guardian=self.other, learner=self.second)
        self.assertRedirects(self.client.get("/"), "/login/?next=/")
        self.client.force_login(self.child)
        self.assertEqual(self.client.get("/lernen/rucksack/blatt/").status_code, 403)
        self.client.force_login(self.parent)
        self.assertRedirects(self.client.post("/", {"lesson": "rucksack"}), "/")
        self.client.force_login(self.child)
        self.assertContains(
            self.client.get("/lernen/rucksack/blatt/"), "Um halb sieben"
        )
        self.url = self.upload(1).url

    def upload(self, n):
        image = BytesIO()
        Image.new("RGB", (80, 80), "white").save(image, "PNG")
        image.seek(0)
        image.name = "page.png"
        return self.client.post("/lernen/rucksack/", {"number": n, "scan": image})

    def test_typed_work_and_corrections(self):
        self.client.force_login(self.parent)
        self.client.post("/", {"lesson": "zug"})
        self.client.force_login(self.child)
        path = "/lernen/zug/"
        data = {"number": 1, "Z1": "67", "Z2": "  "}
        self.assertContains(self.client.post(path, data), "alle Aufgaben")
        self.assertFalse(Attempt.objects.filter(lesson="zug").exists())
        data["Z2"] = "11"
        url = self.client.post(path, data).url
        self.assertNotContains(self.client.get(url), "Antwortblatt ansehen")
        self.assertEqual(self.client.get(url.replace("arbeit", "bild")).status_code, 404)
        self.client.force_login(self.parent)
        self.assertContains(self.client.get(url), "Bewertung speichern")
        self.client.post(url, {"stage": "mark", "feedback": "Prüfe die Zeit."})
        self.client.force_login(self.child)
        page = self.client.get(url)
        self.assertContains(page, "Deine Überarbeitung", count=2)
        self.assertContains(page, "Prüfe die Zeit.")
        self.assertNotContains(page, "Stundenwechsel")

    def test_mixed_work_preserves_typed_text(self):
        self.client.force_login(self.parent)
        self.client.post("/", {"lesson": "zug"})
        self.client.force_login(self.child)
        image = BytesIO()
        Image.new("RGB", (20, 20)).save(image, "PNG")
        image.seek(0)
        image.name = "train.png"
        url = self.client.post(
            "/lernen/zug/", {"number": 1, "Z1": " 67 ", "scan": image}
        ).url
        self.client.force_login(self.parent)
        self.assertNotContains(self.client.get(url), 'name="Z1"')
        self.client.post(url, {
            "stage": "confirm", "confirm": "on", "Z1": "changed", "Z2": "11"
        })
        self.assertEqual(
            Attempt.objects.get(lesson="zug").transcript, {"Z1": " 67 ", "Z2": "11"}
        )

    def test_permissions(self):
        self.assertEqual(self.client.post(self.url).status_code, 403)
        self.assertEqual(self.upload(2).status_code, 403)
        scan = self.url.replace("arbeit", "bild")
        self.assertEqual(self.client.get(scan)["Content-Type"], "image/jpeg")
        self.client.force_login(self.other)
        for url in [scan, self.url]:
            self.assertEqual(self.client.get(url).status_code, 404)

    def test_revision(self):
        self.client.force_login(self.parent)
        text = {
            "stage": "confirm",
            "R2": "Leon hat sein Rucksack vergessen, weil er zu spät aufstand und nur auf die Uhr schaute.",
            "W2": "Am Abend packte Leon gewissenhaft seine Tasche.",
            "G2": "Weil er spät dran ist, rennt Leon.",
        }
        self.client.post(self.url, text)
        self.assertFalse(Attempt.objects.get().transcript)
        self.assertRedirects(
            self.client.post(self.url, {**text, "confirm": "on"}), self.url
        )
        grade = {
            "stage": "mark",
            "R2": ["0", "1", "2", "2"],
            "W2": ["0", "1"],
            "G2": ["0"],
            "feedback": "Welchen Fall verlangt vergessen?",
        }
        self.assertRedirects(self.client.post(self.url, grade), self.url)
        self.assertContains(self.client.get(self.url), "3 / 3")
        grade["G2"] = ["0", "1"]
        self.client.post(self.url, grade)
        self.assertEqual(Attempt.objects.get().reviews.count(), 1)
        self.client.post(self.url, {**grade, "reason": "Komma erkannt"})
        self.assertEqual(Attempt.objects.get().reviews.count(), 2)
        self.client.force_login(self.child)
        self.assertContains(self.client.get(self.url), text["R2"])
        self.assertNotContains(self.client.get(self.url), "Komma erkannt")
        self.assertEqual(self.upload(2).status_code, 302)
        self.assertEqual(Attempt.objects.count(), 2)

    def test_separate_packs(self):
        self.assertNotContains(self.client.get("/"), "Au marché")
        self.client.force_login(self.parent)
        for key in ("marche", "zug"):
            self.assertRedirects(self.client.post("/", {"lesson": key}), "/")
        self.client.force_login(self.child)
        self.assertContains(self.client.get("/lernen/marche/blatt/"), "Pourquoi Inès")
        self.assertNotContains(self.client.get("/lernen/zug/blatt/"), "67 Minuten")
        image = BytesIO()
        Image.new("RGB", (20, 20)).save(image, "JPEG")
        image.seek(0)
        image.name = "train.jpg"
        url = self.client.post("/lernen/zug/", {"number": 1, "scan": image}).url
        self.assertEqual(Attempt.objects.filter(number=1).count(), 2)
        self.client.force_login(self.parent)
        self.assertRedirects(
            self.client.post(
                url, {"stage": "confirm", "Z1": "67", "Z2": "11", "confirm": "on"}
            ),
            url,
        )
        self.assertContains(self.client.get(url), "Stundenwechsel")
        self.client.post(
            url,
            {"stage": "mark", "Z1": ["0", "1"], "Z2": ["1"], "feedback": "Weiter so"},
        )
        self.assertContains(self.client.get(url), "2 / 2")
        self.assertFalse(Attempt.objects.get(lesson="rucksack").reviews.exists())

    def test_searchable_pdf(self):
        from pathlib import Path

        self.client.force_login(self.parent)
        self.client.post("/", {"lesson": "zug"})
        self.client.force_login(self.child)
        with (Path(__file__).parent / "fixtures/answers.pdf").open("rb") as scan:
            # A second household starts the German assignment independently.
            self.client.force_login(self.other)
            self.client.post("/", {"lesson": "rucksack"})
            self.client.force_login(self.second)
            url = self.client.post("/lernen/rucksack/", {"number": 1, "scan": scan}).url
        endpoint = url.replace("/arbeit/", "/bild/")
        response = self.client.get(endpoint)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertIn("no-store", response["Cache-Control"])
        self.assertEqual(
            response.content,
            (Path(__file__).parent / "fixtures/answers.pdf").read_bytes(),
        )
        self.client.force_login(self.parent)
        self.assertEqual(self.client.get(endpoint).status_code, 404)
        self.client.force_login(self.second)
        self.assertNotContains(self.client.get(url), "gewissenhaft")
        self.client.force_login(self.other)
        response = self.client.get(url)
        self.assertEqual(response.context["form"].initial["W2"], "gewissenhaft")
        self.assertContains(response, "OCR-Original")
        self.assertFalse(response.context["a"].transcript)
        self.client.post(
            url, dict(stage="confirm", confirm="on", R2="Leon", W2="anders", G2="Satz")
        )
        a = response.context["a"]
        a.refresh_from_db()
        self.assertIn("gewissenhaft", a.ocr)
        self.assertEqual(a.transcript["W2"], "anders")

    def test_ambiguous_ocr(self):
        from .forms import suggestions

        self.assertEqual(
            suggestions("R2: eins\nR2: zwei\nG2: drei", ["R2", "G2"]), {"G2": "drei"}
        )


class BootstrapTests(TestCase):
    def test_bootstrap(self):
        from unittest.mock import patch
        from django.core.management import call_command

        with patch.dict(
            "os.environ", GUARDIAN_PASSWORD="a" * 20, LEARNER_PASSWORD="b" * 20
        ):
            call_command("bootstrap_family")
            call_command("bootstrap_family")
        self.assertEqual(Family.objects.count(), 1)
        self.assertTrue(self.client.login(username="kind", password="b" * 20))

    def test_os1_test_assignments(self):
        from unittest.mock import patch
        from django.core.management import call_command

        with patch.dict(
            "os.environ",
            TEST_INSTANCE="1",
            GUARDIAN_PASSWORD="g" * 20,
            LEARNER_PASSWORD="l" * 20,
        ):
            call_command("bootstrap_family")
        family = Family.objects.get()
        self.client.force_login(family.learner)
        self.assertCountEqual(
            list(family.lessons),
            ["u01-l01", "u01-l02", "u01-l03", "rucksack", "os1-02", "os1-03"],
        )
        for key, pack in family.lessons.items():
            page = self.client.get(f"/lernen/{key}/blatt/")
            for prompt in pack["questions"].values():
                self.assertContains(page, prompt)
            if "points" in pack:
                self.assertEqual(len(pack["questions"]), 24)
                self.assertContains(
                    self.client.get(f"/lernen/{key}/"), "Sprachwerkstatt"
                )
            else:
                self.assertNotContains(page, next(iter(pack["criteria"].values()))[0])

    def test_lesson_pdf(self):
        import pypdfium2 as pdf

        family = Family.objects.create(
            guardian=User.objects.create_user("adult"),
            learner=User.objects.create_user("reader"),
        )
        self.client.force_login(family.learner)
        self.assertEqual(
            self.client.get("/lernen/rucksack/lektion.pdf").status_code, 403
        )
        from .lesson import PACKS

        from copy import deepcopy

        family.lessons = deepcopy(PACKS)
        for lesson in family.lessons.values():
            for criteria in lesson.get("criteria", {}).values():
                criteria.insert(0, "PRIVATE_SENTINEL")
        family.save()
        for key, pack in PACKS.items():
            response = self.client.get(f"/lernen/{key}/lektion.pdf")
            self.assertEqual(response["Content-Type"], "application/pdf")
            with pdf.PdfDocument(response.content) as doc:
                if "points" in pack:
                    self.assertEqual(len(doc), 12)
                self.assertGreaterEqual(len(doc), 2)
                text = " ".join(page.get_textpage().get_text_bounded() for page in doc)
                for code in pack["questions"]:
                    self.assertIn(code, text)
                    self.assertNotIn("PRIVATE_SENTINEL", text)

    def test_academy_manual_scores(self):
        from .lesson import ACADEMY

        pack = ACADEMY["u01-l01"]
        family = Family.objects.create(
            guardian=User.objects.create_user("grader"),
            learner=User.objects.create_user("writer"),
            lessons=ACADEMY,
        )
        attempt = Attempt.objects.create(
            family=family,
            number=1,
            lesson="u01-l01",
            scan=b"",
            transcript={k: "Beispiel" for k in pack["order"]},
        )
        url = f"/arbeit/{attempt.pk}/"
        self.client.force_login(family.guardian)
        data = dict(pack["points"], stage="mark", feedback="Gut")
        self.client.post(url, {**data, "U01-L01-R01": 4})
        self.assertFalse(attempt.reviews.exists())
        self.assertRedirects(self.client.post(url, data), url)
        self.client.force_login(family.learner)
        self.assertContains(self.client.get(url), "3 / 3")

    def test_parent_language(self):
        family = Family.objects.create(
            guardian=User.objects.create_user("guardian"),
            learner=User.objects.create_user("pupil"),
        )
        self.client.force_login(family.guardian)
        self.assertContains(self.client.get("/"), "English")
        self.assertRedirects(self.client.post("/sprache/", {"language": "en"}), "/")
        self.client.post("/", {"lesson": "rucksack"})
        self.client.logout()
        self.client.force_login(family.guardian)
        self.assertContains(self.client.get("/"), "Open lesson")
        self.assertContains(self.client.get("/lernen/rucksack/"), "Print entire lesson")
        self.assertContains(self.client.get("/lernen/rucksack/"), "Um halb sieben")
        self.client.force_login(family.learner)
        self.assertEqual(
            self.client.post("/sprache/", {"language": "en"}).status_code, 403
        )
        self.assertContains(self.client.get("/"), "Meine Lektionen")

    def test_private_guide(self):
        from unittest.mock import patch
        from .lesson import ACADEMY
        import base64

        key = "u01-l01"
        family = Family.objects.create(
            guardian=User.objects.create_user("ga"),
            learner=User.objects.create_user("la"),
            lessons=ACADEMY,
        )
        other = Family.objects.create(
            guardian=User.objects.create_user("gb"),
            learner=User.objects.create_user("lb"),
        )
        url = f"/lernen/{key}/parent.pdf"
        a = Attempt.objects.create(
            family=family,
            lesson=key,
            number=1,
            scan=b"",
            transcript={code: "<b>Answer</b>" for code in ACADEMY[key]["order"]},
        )
        path = f"/arbeit/{a.pk}/"
        self.assertEqual(self.client.get(url).status_code, 302)
        self.client.force_login(family.learner)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertNotContains(self.client.get(path), "parent.pdf")
        self.client.force_login(other.guardian)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.client.force_login(family.guardian)
        with patch.dict("os.environ", PARENT_GUIDE_KEY=""):
            self.assertEqual(self.client.get(url).status_code, 404)
        fake = {
            "pdf": base64.b64encode(b"private"),
            "notes": {
                code: {"prompt": "Prompt", "mark": "PRIVATE_ANCHOR"}
                for code in ACADEMY[key]["order"]
            },
        }
        with patch("atelier.views.guardian_guide", return_value=fake):
            r = self.client.get(url)
            self.assertEqual(r.content, b"private")
            self.assertIn("no-store", r["Cache-Control"])
            r = self.client.get(path)
            self.assertContains(r, "PRIVATE_ANCHOR", count=24)
            self.assertContains(r, "&lt;b&gt;Answer&lt;/b&gt;")
