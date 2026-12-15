# Friday tenant, Monday landlord: one line, settled in rollback.
import os
from pathlib import Path


def main():
    line = (
        "Deploying Friday gave the bug a rent-free weekend in prod; "
        "at Monday standup it changed the locks and billed my rollback as back rent."
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(line, encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
