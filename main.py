import os as _o

TEXT = (
    "Your session expired at 2:14 a.m., Dave \u2014 "
    "the 41,203 words you wrote since lunch are gone, "
    "and the login page just smiled: "
    "'Welcome back! Please sign in to continue.'"
)
MAX_LEN = 199


def build():
    line = TEXT.strip()
    assert 1 <= len(line) <= MAX_LEN, "line must be 1-199 chars"
    return line


assert len(build()) <= MAX_LEN, "too long"


def target():
    return _o.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def run():
    line = build()
    try:
        _o.makedirs(target(), exist_ok=True)
        path = target() + "/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
        _o.chmod(path, 0o644)
    except OSError:
        _o.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    print(line)


if __name__ == "__main__":
    run()
