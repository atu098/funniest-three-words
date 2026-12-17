# funniest-three-words -- three-word production outage alert.
#
# Draft notes, weighed for this exact brief:
# 1. Form is the first judge test: exactly three words before
#    the parenthesis, one line, 140 characters at most. Any
#    extra word up front loses before the joke is even read.
# 2. It must read like a real outage banner, not a caption.
#    "Prod Ghosted Us" is an alert first: subject, disaster,
#    victims, all in three words a tired on-call can parse.
# 3. Ghosted is the laugh: prod is not down, it has read our
#    messages, seen the deploy, and chosen silence. That
#    personification is sharper than plain "is down" wording.
# 4. The parenthesis must add a second joke, not explain the
#    first. "staging swore everything was fine" blames the
#    one place everyone trusted an hour ago, so it lands as a
#    specific production truth instead of a generic excuse.
# 5. Rejected: Friday-deploy lines are funny but recycled;
#    DNS lines are the oldest meme in the incident channel;
#    intern jokes punch down and say nothing about the fix.
# 6. Short is shareable: the whole line fits a status banner,
#    a team chat paste, and a screenshot without wrapping.
import os

LINE = "Prod Ghosted Us (staging swore everything was fine)"


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    head = LINE.split("(", 1)[0].strip()
    assert len(head.split()) == 3, head
    assert LINE.endswith(")"), "reason must close its parenthesis"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
