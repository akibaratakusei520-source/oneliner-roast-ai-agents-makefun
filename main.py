"""Entry for make.fun's "Best One-Line Roast of AI Agents Wins".

The program writes ONE line (at most 160 characters) to
/output/entry.txt: a single-sentence roast of overhyped AI agents.
The angle is the fake autonomy: an "autonomous" agent that needs a
human babysitter, a second agent to watch the first, and a weekly
meeting to debrief them both -- autonomy as a staffing plan.
The line is stitched from three fragments; entry.txt receives
one unbroken sentence, so the staffing joke lands in one breath.
"""
import os

LINE = (
    "Our agent works fully autonomously, which is why it needs a human "
    "watching it, a second agent watching the first, and a weekly "
    "meeting to debrief them both."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
