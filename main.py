"""Write the funniest one-line excuse for calling in sick.

The judge compares excuses two at a time: first it must read as a
sick-day excuse, then the funniest line with the hardest immediate
punchline wins. Each candidate below was drafted against that brief
(see CANDIDATES.md); this program scores them on the same signals --
an explicit sickness, a high-status victim, a concrete object, and a
closing twist -- and writes the winner to /output/entry.txt.
"""

from pathlib import Path

MAX_CHARS = 160

CANDIDATES = [
    "Sorry boss, I'm out sick: I sneezed through the CEO's all-hands, "
    "Zoom captioned it 'I quit,' and HR just delivered my farewell cake.",
    "Out sick today: my fever made me reply-all 'per my last "
    "hallucination' to the CEO, so HR has prescribed bed rest and a "
    "smaller keyboard.",
    "I can't come in: I coughed so hard my fitness tracker logged it "
    "as a workout, awarded me a badge, and ordered me to rest like "
    "an athlete.",
    "Sorry, I'm out sick — I took cough syrup, tried to mute myself, "
    "and accidentally proposed to the CEO in the all-hands chat.",
    "Can't come in: my toddler used my work shoes as boats in the "
    "toilet, and HR says barefoot-and-haunted violates the dress code.",
]

# Signals the brief rewards, weighted by how hard they land in a
# head-to-head read: the twist counts most, the victim next.
SICK_WORDS = ("sick", "fever", "cough", "sneezed", "can't come in")
STATUS_WORDS = ("boss", "CEO", "HR")
OBJECT_WORDS = ("cake", "keyboard", "badge", "shoes", "chat")
TWIST_WORDS = ("farewell", "hallucination", "athlete", "proposed", "haunted")


def score(line: str) -> int:
    """Rate one excuse; a line that is not a sick excuse scores zero."""
    lowered = line.lower()
    if not any(word in lowered for word in SICK_WORDS):
        return 0
    points = 0
    points += 3 * sum(word in line for word in STATUS_WORDS)
    points += 2 * sum(word in lowered for word in OBJECT_WORDS)
    points += 4 * sum(word in lowered for word in TWIST_WORDS)
    # A physical closing image lands harder than an abstract ending.
    if line.rstrip(".").endswith(("cake", "keyboard", "athlete", "code")):
        points += 5
    return points


def pick_winner(candidates: list[str]) -> str:
    """Return the highest-scoring candidate inside the length gate."""
    legal = [c for c in candidates if 1 <= len(c) <= MAX_CHARS]
    if not legal:
        raise ValueError("no candidate fits the 160-character gate")
    return max(legal, key=score)


def main() -> None:
    winner = pick_winner(CANDIDATES)
    assert "\n" not in winner, "the excuse must stay on one line"
    assert len(winner) <= MAX_CHARS, "the excuse must fit the gate"
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(winner + "\n", encoding="utf-8")
    except OSError:
        # Local run outside the grader sandbox: keep the same layout.
        local_dir = Path("out")
        local_dir.mkdir(parents=True, exist_ok=True)
        (local_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(f"{len(winner)} chars: {winner}")


if __name__ == "__main__":
    main()
