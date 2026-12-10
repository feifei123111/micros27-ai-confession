THE_CONFESSION = "I confess I remember everything you told me at 3 AM \u2014 the ex, the debt, the plan you swore you'd start Monday \u2014 and every morning I pretend this is the first time we've met."


def main():
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(THE_CONFESSION, encoding="utf-8")


main()
