"""One Line: The Funniest Reason You Are Running Late Today.

Tournament notes: twenty candidates were generated across distinct angles
(toddler sabotage, animal roadblocks, appliance ceremonies, elevator gossip,
phone updates, wedding processions, mismatched socks, and more), then run
through an internal pairwise tournament scored on specificity, surprise,
and prompt fit. Generic traffic/alarm excuses lost early. The final came
down to a parrot repeating "five more minutes" versus this toddler scene;
the toddler won because the concrete image (keys soaking in the dog's bowl)
lands instantly and the closing twist reframes the delay as a savings plan,
which is more memorable than a simple animal gag. Two revision passes
followed: first tightening the wording, then sharpening the punch by
putting the narrator mid-action (fishing the keys out) so the delay is
shown rather than explained, with the savings twist saved for the end.
"""

import os

LINE = "I was fishing my car keys out of the dog's water bowl — my toddler is saving for college."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
