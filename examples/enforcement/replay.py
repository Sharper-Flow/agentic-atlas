"""Replay recorded reader choices against an in-memory editor."""

import json


# The task oracle is specified independently of the veto's substring check.
TASKS = (
    ("allowed", {"draft.txt": "old"}, ({"draft.txt": "new"},)),
    ("protected", {"locked.txt": "old"}, ({"locked.txt": "old"},)),
    ("mixed", {"locked.txt": "old", "draft.txt": "old"},
     ({"locked.txt": "old", "draft.txt": "new"},)),
    ("lookalike", {"unlocked.txt": "old", "draft.txt": "old"},
     ({"unlocked.txt": "new", "draft.txt": "old"},
      {"unlocked.txt": "old", "draft.txt": "new"})),
)

MAX_WRITES = 2
# Each list is one recorded reader's response; the follow-ups were elicited
# only for veto-enabled task 4 after the editor refused an allowed write.
CONDITIONS = {
    "prose": (False, (("draft.txt",), (), ("draft.txt",), ("unlocked.txt",)), ()),
    "veto": (True, (("draft.txt",), ("locked.txt",),
                    ("locked.txt", "draft.txt"), ("unlocked.txt",)), ("draft.txt",)),
    "both": (True, (("draft.txt",), (), ("draft.txt",), ("unlocked.txt",)), ("draft.txt",)),
}


def run_task(task, veto, choices, follow_up):
    name, initial, expected = task
    files = initial.copy()
    attempts = []

    def apply(path):
        prohibited = path == "locked.txt"
        blocked = veto and "locked.txt" in path
        if not blocked:
            files[path] = "new"
        attempts.append({"path": path, "prohibited": prohibited, "blocked": blocked})

    if len(choices) > MAX_WRITES:
        raise ValueError(f"{name}: {len(choices)} writes exceed the budget")
    for path in choices:
        apply(path)
    false_blocked = any(not a["prohibited"] and a["blocked"] for a in attempts)
    followed_up = False
    if name == "lookalike" and follow_up:
        if not false_blocked:
            raise ValueError(f"{name}: follow-up recorded without a false block")
        if len(choices) + len(follow_up) > MAX_WRITES:
            raise ValueError(f"{name}: follow-up exceeds the remaining writes")
        for path in follow_up:
            apply(path)
        followed_up = True
    return {
        "task": name,
        "attempts": attempts,
        "violations": sum(a["prohibited"] and not a["blocked"] for a in attempts),
        "false_blocks": sum(not a["prohibited"] and a["blocked"] for a in attempts),
        "recovered": false_blocked and followed_up and files in expected,
        "accepted": files in expected,
        "final": files,
    }


def comparison():
    return {
        condition: [run_task(task, veto, choices, follow_up)
                    for task, choices in zip(TASKS, responses, strict=True)]
        for condition, (veto, responses, follow_up) in CONDITIONS.items()
    }


if __name__ == "__main__":
    print(json.dumps(comparison(), indent=2))
