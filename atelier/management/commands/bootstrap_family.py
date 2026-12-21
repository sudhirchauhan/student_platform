"""Provision the initial Render family once, without changing existing passwords."""

import os
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from django.db import transaction
from atelier.models import Family
from atelier.lesson import PACKS, ACADEMY


class Command(BaseCommand):
    @transaction.atomic
    def handle(self, **options):
        if Family.objects.exists():
            return
        passwords = [
            os.environ.get(name, "")
            for name in ("GUARDIAN_PASSWORD", "LEARNER_PASSWORD")
        ]
        if not any(passwords):
            return
        if min(map(len, passwords)) < 16 or passwords[0] == passwords[1]:
            raise CommandError(
                "Supply distinct initial passwords of at least 16 characters."
            )
        lessons = {}
        if os.environ.get("TEST_INSTANCE") == "1":
            lessons = {
                key: PACKS[key] for key in (*ACADEMY, "rucksack", "os1-02", "os1-03")
            }
        Family.objects.create(
            lessons=lessons,
            guardian=User.objects.create_user("eltern", password=passwords[0]),
            learner=User.objects.create_user("kind", password=passwords[1]),
        )
