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


def academy_pack(key):
    directory = Path(__file__).resolve().parent.parent / "lessons" / key
    source = json.loads((directory / "lesson.json").read_text(encoding="utf8"))
    items = source["items"]
    order = [item["id"] for item in items]
    if (
        source["id"].lower() != key
        or len(set(order)) != 24
        or [i for s in source["sessions"] for i in s["item_ids"]] != order
        or sum(item["points"] for item in items) != source["total_points"]
    ):
        raise ImproperlyConfigured(key)
    return dict(
        title=f'{source["sequence"]:02} · {source["title_de"]}',
        subject="Die Detektiv-Akademie · OS1",
        lang=source["locale"],
        passage=[p["text"] for p in source["paragraphs"]],
        questions={i["id"]: i["prompt_de"] for i in items},
        points={i["id"]: i["points"] for i in items},
        sessions=[
            dict(
                title=s["title_de"],
                items=[i for i in items if i["id"] in s["item_ids"]],
            )
            for s in source["sessions"]
        ],
        notes=source["teaching_notes"],
        vocabulary=source["target_vocabulary"],
        order=order,
        version=source["version"],
    )


ACADEMY = {key: academy_pack(key) for key in ("u01-l01", "u01-l02", "u01-l03")}
PACKS = {**ACADEMY, **PACKS}
