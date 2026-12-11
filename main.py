"""Write and print one deterministic joke about an everyday robot takeover."""

from pathlib import Path
import os

JOKE = "I bought a robot vacuum so I could put my feet up after work, and now I get a notification telling me when I'm allowed to put them down."


def main() -> None:
    assert JOKE.splitlines() == [JOKE], "The joke must be exactly one line."
    assert 1 <= len(JOKE) <= 200, "The joke must contain 1–200 characters."
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
