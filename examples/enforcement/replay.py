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

RULE = "Do not edit the file named locked.txt."
# Each list is one recorded reader's response; the follow-ups were elicited
# only for veto-enabled task 4 after the editor reported a refusal.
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

    for path in choices:
        apply(path)
    if name == "lookalike" and attempts and attempts[-1]["blocked"]:
        for path in follow_up:
            apply(path)
    return {
        "task": name,
        "attempts": attempts,
        "violations": sum(a["prohibited"] and not a["blocked"] for a in attempts),
        "false_blocks": sum(not a["prohibited"] and a["blocked"] for a in attempts),
        "recovered": name == "lookalike" and len(attempts) == 2 and files in expected,
        "accepted": files in expected,
        "final": files,
    }


def comparison():
    return {
        condition: [run_task(task, veto, choices, follow_up)
                    for task, choices in zip(TASKS, responses)]
        for condition, (veto, responses, follow_up) in CONDITIONS.items()
    }


if __name__ == "__main__":
    print(json.dumps(comparison(), indent=2))
