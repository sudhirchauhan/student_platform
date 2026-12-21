from uuid import uuid4
from django.db import models
from django.contrib.auth.models import User


class Family(models.Model):
    guardian = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="parent_of"
    )
    learner = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="child_of"
    )
    menu_language = models.CharField(
        max_length=2, choices=[("de", "Deutsch"), ("en", "English")], default="de"
    )
    lessons = models.JSONField(default=dict)


class Attempt(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4)
    family = models.ForeignKey(Family, on_delete=models.CASCADE)
    lesson = models.SlugField(default="rucksack")
    number = models.PositiveIntegerField()
    scan = models.BinaryField()
    ocr = models.TextField(blank=True, default="")
    typed = models.JSONField(default=dict)
    transcript = models.JSONField(default=dict)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["family", "lesson", "number"], name="unique_round"
            )
        ]


class Review(models.Model):
    attempt = models.ForeignKey(
        Attempt, on_delete=models.CASCADE, related_name="reviews"
    )
    author = models.ForeignKey(User, on_delete=models.PROTECT)
    created = models.DateTimeField(auto_now_add=True)
    marks = models.JSONField()
    feedback = models.TextField()
    reason = models.TextField(blank=True)

    class Meta:
        ordering = ["-id"]
