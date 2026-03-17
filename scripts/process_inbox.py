#!/usr/bin/env python3

from pathlib import Path
from typing import Dict, List

from common import bullet_list, compact_lines, ensure_workspace, get_root, read_json, sentenceize


GENERIC_ASSUMPTIONS = [
    "The idea is still early, so the first pass should optimize for clarity over completeness.",
    "The first deliverable should be something small enough to review quickly and iterate on later.",
]

GENERIC_NEXT_STEPS = [
    "Clarify the primary user and the single most important outcome.",
    "Break the work into one thin first slice that can be completed independently.",
    "List any assets, integrations, or constraints that could block implementation.",
    "Choose the initial stack or toolchain only after the first slice is clear.",
]


def derive_goal(text: str) -> str:
    lines = compact_lines(text)
    if not lines:
        return "Turn this idea into a concrete first implementation slice."
    first = lines[0]
    return sentenceize(f"Create an initial project direction based on: {first}")


def infer_assumptions(text: str) -> List[str]:
    assumptions = list(GENERIC_ASSUMPTIONS)
    lowered = text.lower()
    if "app" in lowered:
        assumptions.append("This may become an app flow, so screens and core user actions should be sketched before implementation.")
    if "website" in lowered or "landing page" in lowered:
        assumptions.append("This may need a public-facing page, so messaging and one clear call to action should be drafted early.")
    if "ai" in lowered or "agent" in lowered:
        assumptions.append("The idea may involve AI behavior, so inputs, outputs, and user review points should be defined up front.")
    return assumptions


def infer_outline(text: str) -> List[str]:
    lowered = text.lower()
    outline = [
        "Restate the idea in one sentence and define the smallest useful version.",
        "Identify the main user action and the artifact or outcome they expect.",
        "Sketch the minimum workflow needed to prove the idea works.",
    ]
    if "bot" in lowered or "telegram" in lowered:
        outline.append("Define the message flow, triggers, and how responses or follow-up actions are stored.")
    if "dashboard" in lowered or "admin" in lowered:
        outline.append("List the key views and the one or two highest-value metrics or controls.")
    if "automation" in lowered or "workflow" in lowered:
        outline.append("Document the trigger, the processing step, and the completion signal.")
    return outline


def infer_next_steps(text: str) -> List[str]:
    steps = list(GENERIC_NEXT_STEPS[:3])
    lowered = text.lower()
    if "design" in lowered:
        steps.append("Collect 2 to 3 reference patterns so the visual direction is intentional before building.")
    elif "data" in lowered or "database" in lowered:
        steps.append("Write down the minimum data model needed for the first slice.")
    else:
        steps.append(GENERIC_NEXT_STEPS[3])
    return steps[:5]


def infer_open_questions(text: str) -> List[str]:
    lowered = text.lower()
    questions = [
        "What would make this worth continuing after the first version?",
        "What should be explicitly out of scope for the first pass?",
    ]
    if "for" not in lowered:
        questions.append("Who is this for, and what problem are they trying to solve?")
    if "mobile" not in lowered and "web" not in lowered and "app" not in lowered:
        questions.append("Should the first version be mobile-first, web-first, or just a planning artifact?")
    return questions


def build_plan(payload: Dict) -> str:
    text = payload.get("text", "").strip()
    title = payload.get("title") or "Untitled idea"
    assumptions = infer_assumptions(text)
    outline = infer_outline(text)
    next_steps = infer_next_steps(text)
    questions = infer_open_questions(text)
    goal = derive_goal(text)
    excerpt = sentenceize(text[:240]) if text else "No text was provided."

    return f"""# {title}

## Summary
{goal}

## Raw Idea
> {excerpt}

## Interpreted Goal
{goal}

## Assumptions
{bullet_list(assumptions)}

## Implementation Outline
{bullet_list(outline)}

## Next Steps
{bullet_list(next_steps)}

## Open Questions
{bullet_list(questions)}
"""


def process_file(root: Path, inbox_path: Path) -> Path:
    payload = read_json(inbox_path)
    stem = inbox_path.stem
    plan_path = root / "plans" / f"{stem}.md"
    done_path = root / "status" / f"{stem}.done"
    if not plan_path.exists():
        plan_path.write_text(build_plan(payload))
    done_path.write_text("processed\n")
    return plan_path


def main() -> int:
    root = get_root()
    ensure_workspace(root)
    pending = []
    for inbox_path in sorted((root / "inbox").glob("*.json")):
        if not (root / "status" / f"{inbox_path.stem}.done").exists():
            pending.append(inbox_path)

    for inbox_path in pending:
        process_file(root, inbox_path)

    print(f"Processed {len(pending)} inbox item(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
