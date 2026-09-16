"""Compile compact topic fact banks into content/questions/*.json and mocks.json."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BANK_DIR = Path(__file__).resolve().parent
MOCKS_PATH = ROOT / "content" / "mocks.json"
INDEX_PATH = ROOT / "content" / "questions.json"

TOPICS = [
    "school-education",
    "working-life",
    "critical-thinking",
    "new-in-norway",
    "families",
    "leisure",
    "health",
    "personal-finances",
    "free-independent-life",
    "this-is-norway",
    "history",
    "human-rights-democracy",
    "sustainability",
]

LEGACY_IDS = {
    "Når fikk Norge sin egen grunnlov?": "q-history-1",
    "Hva skjedde i Norge under andre verdenskrig?": "q-history-2",
    "Hva er hovedstaden i Norge?": "q-geo-1",
    "Hvilket land grenser Norge ikke til?": "q-geo-2",
    "Hva er Stortinget?": "q-demo-1",
    "Hvem kan stemme ved stortingsvalg i Norge?": "q-demo-2",
    "Hva er sant om grunnskolen i Norge?": "q-work-1",
    "Hva hjelper NAV blant annet med?": "q-work-2",
    "Når er Norges nasjonaldag?": "q-family-1",
    "Hva er en sentral verdi i norsk samfunnsliv?": "q-family-2",
    "Hva er sant om diskriminering i Norge?": "q-rights-1",
    "Hvorfor betaler mange skatt i Norge?": "q-rights-2",
}


def loc(pair: tuple[str, str]) -> dict[str, str]:
    return {"no": pair[0], "en": pair[1]}


def load_module(topic_id: str):
    path = BANK_DIR / f"{topic_id.replace('-', '_')}.py"
    spec = importlib.util.spec_from_file_location(topic_id, path)
    if spec is None or spec.loader is None:
        raise FileNotFoundError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def shuffle_options(
    qid: str,
    correct: tuple[str, str],
    wrongs: list[tuple[str, str]],
) -> tuple[list[dict], str]:
    rng = random.Random(int(hashlib.sha256(qid.encode("utf-8")).hexdigest(), 16) % (2**32))
    items = [(correct, True), *[(w, False) for w in wrongs]]
    rng.shuffle(items)
    options = []
    correct_id = "a"
    for i, (text, is_ok) in enumerate(items):
        oid = "abcd"[i]
        options.append({"id": oid, "text": loc(text)})
        if is_ok:
            correct_id = oid
    return options, correct_id


def expand_facts(topic_id: str, facts: list[dict]) -> list[dict]:
    questions: list[dict] = []
    n = 0
    for fact in facts:
        stems = fact["stems"]
        if len(stems) != 4:
            raise ValueError(f"{topic_id}: each fact needs 4 stems, got {len(stems)}")
        if len(fact["wrongs"]) != 3:
            raise ValueError(f"{topic_id}: each fact needs 3 wrongs")
        for stem in stems:
            n += 1
            qid = LEGACY_IDS.get(stem[0], f"{topic_id}-{n:03d}")
            options, correct_id = shuffle_options(qid, fact["correct"], fact["wrongs"])
            questions.append(
                {
                    "id": qid,
                    "topicId": topic_id,
                    "stem": loc(stem),
                    "options": options,
                    "correctOptionId": correct_id,
                    "explanation": loc(fact["exp"]),
                }
            )
    if len(questions) != 100:
        raise ValueError(f"{topic_id}: expected 100 questions, got {len(questions)}")
    ids = [q["id"] for q in questions]
    if len(set(ids)) != 100:
        raise ValueError(f"{topic_id}: duplicate ids")
    stems = [q["stem"]["no"] for q in questions]
    if len(set(stems)) != 100:
        raise ValueError(f"{topic_id}: duplicate Norwegian stems")
    return questions


def pick(ids: list[str], rng: random.Random, n: int, used: set[str]) -> list[str]:
    pool = [i for i in ids if i not in used]
    rng.shuffle(pool)
    chosen = pool[:n]
    used.update(chosen)
    return chosen


def build_mocks(all_questions: list[dict]) -> list[dict]:
    by_topic: dict[str, list[str]] = {t: [] for t in TOPICS}
    for q in all_questions:
        by_topic[q["topicId"]].append(q["id"])

    def leftover_pool(used: set[str]) -> list[str]:
        pool: list[str] = []
        for topic in TOPICS:
            pool.extend(i for i in by_topic[topic] if i not in used)
        return pool

    def fill(rng: random.Random, n: int, used: set[str]) -> list[str]:
        pool = leftover_pool(used)
        rng.shuffle(pool)
        chosen = pool[:n]
        used.update(chosen)
        if len(chosen) != n:
            raise ValueError(f"expected {n} extra questions, got {len(chosen)}")
        return chosen

    def mix(rng: random.Random, total: int, used: set[str]) -> list[str]:
        chosen: list[str] = []
        for topic in TOPICS:
            chosen.extend(pick(by_topic[topic], rng, 2, used))
        chosen.extend(fill(rng, total - len(chosen), used))
        rng.shuffle(chosen)
        if len(chosen) != total:
            raise ValueError(f"expected {total} questions, got {len(chosen)}")
        return chosen

    all_ids = {q["id"] for q in all_questions}
    missing_legacy = [i for i in LEGACY_IDS.values() if i not in all_ids]
    if missing_legacy:
        raise ValueError(f"missing legacy ids: {missing_legacy}")

    used: set[str] = set()
    demo_social = [
        "q-history-1",
        "q-geo-1",
        "q-demo-1",
        "q-family-1",
        "q-rights-1",
    ]
    demo_cit = [
        "q-history-2",
        "q-geo-2",
        "q-demo-2",
        "q-work-1",
        "q-family-2",
    ]
    used.update(demo_social)
    used.update(demo_cit)
    demo_social.extend(fill(random.Random(17), 10, used))
    demo_cit.extend(fill(random.Random(18), 10, used))

    used_paid: set[str] = set(demo_social) | set(demo_cit)
    mocks = []
    for exam, prefix in (("social-studies", "mock-social"), ("citizenship", "mock-citizenship")):
        for n in (1, 2, 3):
            rng = random.Random(100 + n + (0 if exam == "social-studies" else 50))
            count = 36 if exam == "citizenship" else 38
            qids = mix(rng, count, used_paid)
            mocks.append(
                {
                    "id": f"{prefix}-{n}",
                    "exam": exam,
                    "title": {
                        "no": f"Mock-prøve {n}",
                        "en": f"Mock exam {n}",
                    },
                    "isDemo": False,
                    "durationMinutes": 45,
                    "passingScore": 67 if exam == "citizenship" else 79,
                    "questionIds": qids,
                }
            )

    return [
        {
            "id": "demo-social-studies",
            "exam": "social-studies",
            "title": {
                "no": "Gratis prøve — samfunnskunnskap",
                "en": "Free practice — social studies",
            },
            "isDemo": True,
            "durationMinutes": 20,
            "passingScore": 60,
            "questionIds": demo_social,
        },
        {
            "id": "demo-citizenship",
            "exam": "citizenship",
            "title": {
                "no": "Gratis prøve — statsborgerprøven",
                "en": "Free practice — citizenship",
            },
            "isDemo": True,
            "durationMinutes": 20,
            "passingScore": 60,
            "questionIds": demo_cit,
        },
        *mocks,
    ]


def main() -> None:
    sys.dont_write_bytecode = True
    all_questions: list[dict] = []
    for topic_id in TOPICS:
        module = load_module(topic_id)
        questions = expand_facts(topic_id, module.FACTS)
        all_questions.extend(questions)
        print(f"{topic_id}: {len(questions)}")

    stems_no = [q["stem"]["no"] for q in all_questions]
    dupes = [s for s in stems_no if stems_no.count(s) > 1]
    if dupes:
        raise ValueError(f"duplicate Norwegian stems across topics: {sorted(set(dupes))}")

    INDEX_PATH.write_text(json.dumps(all_questions, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    mocks = build_mocks(all_questions)
    MOCKS_PATH.write_text(json.dumps(mocks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"total: {len(all_questions)}")
    print(f"mocks: {len(mocks)}")


if __name__ == "__main__":
    main()
