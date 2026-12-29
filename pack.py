"""Pack the theme files Whiskers writes to src/ into themes/*.mvtheme.

A .mvtheme file is a ZIP archive with the theme as theme.json at its root.
"""

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    out = ROOT / "themes"
    out.mkdir(exist_ok=True)
    for source in sorted((ROOT / "src").glob("*.json")):
        # A fixed date and no compression keep the files identical on every machine.
        entry = zipfile.ZipInfo("theme.json", (1980, 1, 1, 0, 0, 0))
        entry.create_system = 0
        text = source.read_text(encoding="utf-8")
        path = out / f"{source.stem}.mvtheme"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as archive:
            archive.writestr(entry, text)
        print(path.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
