from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from django.db import transaction
from getpass import getpass
from atelier.models import Family


class Command(BaseCommand):
    help = "Create a guardian and learner with separate logins"

    @transaction.atomic
    def handle(self, **options):
        users = []
        for role in ["Elternteil", "Kind"]:
            name = input(role + " · Benutzername: ").strip()
            password = getpass("Passwort (mindestens 12 Zeichen): ")
            if (
                not name
                or len(password) < 12
                or User.objects.filter(username=name).exists()
            ):
                raise CommandError("Name fehlt, ist vergeben oder Passwort zu kurz.")
            users.append(User.objects.create_user(name, password=password))
        Family.objects.create(guardian=users[0], learner=users[1])
