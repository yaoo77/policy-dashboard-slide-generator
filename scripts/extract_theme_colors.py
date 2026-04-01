#!/usr/bin/env python3
"""Extract color palette from a Digital Agency Dashboard theme JSON file.

Usage:
    python extract_theme_colors.py <theme_name>

Arguments:
    theme_name: One of Blue, LightBlue, Cyan, Green, Orange, Red, SolidGray

Output:
    Prints the theme's color palette as a structured summary.
"""
import json
import sys
import os

THEME_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "templates")

VALID_THEMES = ["Blue", "LightBlue", "Cyan", "Green", "Orange", "Red", "SolidGray"]

# Full palette from guidebook (p.35-37)
FULL_PALETTES = {
    "Blue":      {"50": "#D9E6FF", "200": "#C5D7FB", "400": "#7096F8", "600": "#3460FB", "900": "#0017C1", "1200": "#000060"},
    "LightBlue": {"50": "#F0F9FF", "200": "#C0E4FF", "400": "#57B8FF", "600": "#008BF2", "900": "#0055AD", "1200": "#00234B"},
    "Cyan":      {"50": "#E9F7F9", "200": "#99F2FF", "400": "#2BC8E4", "600": "#00A3BF", "900": "#006F83", "1200": "#003741"},
    "Green":     {"50": "#E6F5EC", "200": "#9BD4B5", "400": "#51B883", "600": "#259D63", "900": "#115A36", "1200": "#032213"},
    "Orange":    {"50": "#FFEEE2", "200": "#FFC199", "400": "#FF8D44", "600": "#FB5B01", "900": "#AC3E00", "1200": "#541E00"},
    "Red":       {"50": "#FDEEEE", "200": "#FFBBBB", "400": "#FF7171", "600": "#FE3939", "900": "#CE0000", "1200": "#620000"},
    "SolidGray": {"50": "#F2F2F2", "200": "#CCCCCC", "400": "#999999", "536": "#767676", "700": "#4D4D4D", "900": "#1A1A1A"},
}

# Semantic colors
SEMANTIC = {
    "success": "#197A4B",
    "error":   "#CE0000",
}

# Common UI colors
UI_COLORS = {
    "background_standard": "#F8F8FB",
    "background_white":    "#FFFFFF",
    "text_black":          "#000000",
    "text_white":          "#FFFFFF",
    "label":               "#626264",
}


def extract(theme_name: str) -> dict:
    """Return structured color info for the given theme."""
    if theme_name not in VALID_THEMES:
        raise ValueError(f"Invalid theme: {theme_name}. Choose from {VALID_THEMES}")

    json_path = os.path.join(THEME_DIR, f"CustomTheme{theme_name}Default_2026.json")
    with open(json_path) as f:
        data = json.load(f)

    return {
        "theme_name": theme_name,
        "full_name": data.get("name", ""),
        "data_colors": data.get("dataColors", [])[:6],
        "palette": FULL_PALETTES.get(theme_name, {}),
        "semantic": SEMANTIC,
        "ui": UI_COLORS,
        "font": {
            "family": "Arial, Helvetica, sans-serif",
            "label_size": 12,
            "text_color": "#000000",
        },
        "page": {
            "width": 1280,
            "height": 720,
            "aspect_ratio": "16:9",
        },
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} <theme_name>")
        print(f"Valid themes: {', '.join(VALID_THEMES)}")
        sys.exit(1)

    theme = sys.argv[1]
    result = extract(theme)
    print(json.dumps(result, indent=2, ensure_ascii=False))
