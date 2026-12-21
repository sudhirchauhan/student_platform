"""Trusted, snapshot-based content packs. Only guardians see the scoring criteria."""

import json
import re
from pathlib import Path
from django.core.exceptions import ImproperlyConfigured


def load_pack(path):
    pack = json.loads(path.read_text(encoding="utf8"))

    def texts(seq):
        return (
            isinstance(seq, list)
            and seq
            and all(isinstance(x, str) and x.strip() for x in seq)
        )

    q = pack.get("questions")
    c = pack.get("criteria")
    if not (
        re.fullmatch("[a-z0-9-]+", path.stem)
        and texts([pack.get("title"), pack.get("subject"), pack.get("lang")])
        and re.fullmatch("[a-z]{2,3}(-[A-Za-z0-9]+)*", pack["lang"])
        and texts(pack.get("passage"))
        and isinstance(q, dict)
        and texts(list(q.values()))
        and isinstance(c, dict)
        and q.keys() == c.keys()
        and all(re.fullmatch("[A-Z][A-Z0-9]*", k) and texts(c[k]) for k in q)
    ):
        raise ImproperlyConfigured(f"Invalid lesson: {path.name}")
    pack["order"] = list(q)
    return pack


PACKS = {
    p.stem: load_pack(p)
    for p in sorted((Path(__file__).resolve().parent.parent / "lessons").glob("*.json"))
}
