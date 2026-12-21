"""Read private resources only for the guardian of the assigned lesson."""

import json
import os

from cryptography.fernet import Fernet, InvalidToken
from django.conf import settings

from .lesson import ACADEMY


def available(key, pack):
    return bool(
        os.environ.get("PARENT_GUIDE_KEY")
        and key in ACADEMY
        and pack.get("version") == ACADEMY[key]["version"]
    )


def guardian_guide(user, family, key):
    pack = family.lessons.get(key)
    if user.pk != family.guardian_id or not pack or not available(key, pack):
        return None
    path = settings.BASE_DIR / "private" / (key + ".enc")
    try:
        box = Fernet(os.environ["PARENT_GUIDE_KEY"].encode())
        data = json.loads(box.decrypt(path.read_bytes()))
    except (InvalidToken, ValueError, OSError):
        return None
    if (
        data["lesson"] != key
        or data["version"] != pack["version"]
        or data["notes"].keys() != pack["questions"].keys()
    ):
        return None
    return data
