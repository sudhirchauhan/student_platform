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
        self.assertEqual(self.client.get("/blatt/").status_code, 403)
        self.client.force_login(self.parent)
        self.assertRedirects(self.client.post("/"), "/")
        self.client.force_login(self.child)
        self.assertContains(self.client.get("/blatt/"), "Um halb sieben")
        self.url = self.upload(1).url

    def upload(self, n):
        image = BytesIO()
        Image.new("RGB", (80, 80), "white").save(image, "PNG")
        image.seek(0)
        image.name = "page.png"
        return self.client.post("/", {"number": n, "scan": image})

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
