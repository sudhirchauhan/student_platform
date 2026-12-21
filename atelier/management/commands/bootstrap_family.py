"""Provision the initial Render family once, without changing existing passwords."""

import os
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from django.db import transaction
from atelier.models import Family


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
        Family.objects.create(
            guardian=User.objects.create_user("eltern", password=passwords[0]),
            learner=User.objects.create_user("kind", password=passwords[1]),
        )
