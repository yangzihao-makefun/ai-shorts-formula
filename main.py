import os

# Revised formula, compressed to the 280-character gate: hook lock (exact
# opening frame, first line, open loop), caption lock (wordwise, placement,
# what gets highlighted), retention beats with a re-hook and a loop-back
# ending, plus the exact tool chain to rerun it tomorrow.
LINE = (
    "HOOK0-2s alarm,balance blurred:'AI farmed while I slept—one thing broke'"
    "(loop:final$).CAPTION wordwise white low-third,yellow numbers/nouns."
    "BEATS2-8s 02:00/03:30/05:00 acts,8-12 break rehook,12-20 fix,20-27 reveal,"
    "27-30 loop tomorrow.Kling9:16+ElevenLabs1.1x+CapCut,-14LUFS"
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
