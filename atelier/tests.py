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
