"""Build the Catppuccin .mvtheme files for Mechvibes from palette.json.

Usage: python build.py [--accent mauve]
Needs only the Python standard library.
"""

import argparse
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FLAVORS = ("latte", "frappe", "macchiato", "mocha")

# Mechvibes (daisyUI) color -> Catppuccin color. "primary" is the accent.
SURFACES = {"base-100": "base", "base-200": "mantle", "base-300": "crust"}
FILLS = {
    "secondary": "pink",
    "accent": "teal",
    "neutral": "surface0",
    "info": "blue",
    "success": "green",
    "warning": "yellow",
    "error": "red",
}

SHAPE = """\
--radius-selector: 1rem;
--radius-field: 0.5rem;
--radius-box: 0.75rem;
--size-selector: 0.25rem;
--size-field: 0.25rem;
--border: 1px;
--depth: 0;
--noise: 0;"""


def contrast(a: str, b: str) -> float:
    """WCAG contrast ratio of two #rrggbb colors."""

    def luminance(color: str) -> float:
        channels = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = (
            c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
            for c in channels
        )
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def theme_colors(flavor: dict, accent: str) -> dict[str, str]:
    palette = {key: color["hex"] for key, color in flavor["colors"].items()}
    colors = {name: palette[source] for name, source in SURFACES.items()}
    colors["base-content"] = palette["text"]
    for name, source in {"primary": accent, **FILLS}.items():
        fill = palette[source]
        colors[name] = fill
        # Text on a fill: whichever palette color reads best on it.
        colors[f"{name}-content"] = max(
            (palette[c] for c in ("base", "crust", "text")),
            key=lambda text: contrast(fill, text),
        )
    return colors


def manifest(flavor: dict, accent: str) -> dict:
    scheme = "dark" if flavor["dark"] else "light"
    lines = [f"color-scheme: {scheme};"]
    lines += [f"--color-{k}: {v};" for k, v in theme_colors(flavor, accent).items()]
    return {
        "format": 1,
        "name": f"Catppuccin {flavor['name']}",
        "description": "Soothing pastel theme. Unofficial port of the Catppuccin palette.",
        "colors": {"custom": {"css": "\n".join([*lines, SHAPE])}},
        "logo": {
            "border_color": "var(--color-primary)",
            "text_color": "var(--color-primary)",
            "shadow_color": "var(--color-primary)",
            "background_color": "var(--color-base-300)",
            "background_image": None,
            "use_background_image": False,
            "muted_background": "var(--color-base-200)",
            "muted_background_image": None,
            "use_muted_background_image": False,
            "dimmed_when_muted": True,
        },
    }


def main() -> None:
    palette = json.loads((ROOT / "palette.json").read_text(encoding="utf-8"))
    accents = [k for k, c in palette["mocha"]["colors"].items() if c["accent"]]
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--accent", choices=accents, default="mauve")
    accent = parser.parse_args().accent

    out = ROOT / "themes"
    out.mkdir(exist_ok=True)
    for key in FLAVORS:
        text = json.dumps(manifest(palette[key], accent), indent=2, ensure_ascii=False)
        # A fixed date keeps the files identical from build to build.
        entry = zipfile.ZipInfo("theme.json", (1980, 1, 1, 0, 0, 0))
        entry.compress_type = zipfile.ZIP_DEFLATED
        path = out / f"catppuccin-{key}.mvtheme"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr(entry, text)
        print(path.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
