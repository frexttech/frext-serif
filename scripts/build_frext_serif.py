"""
Build script for Frext Serif (derived from Adobe Source Serif 4 v4.005).
Generates renamed static TTF/WOFF2 and variable TTF/WOFF2 font binaries
with clean OpenType name tables for Frext Technologies.
"""

from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
SRC_TTF = ROOT / "_source-serif" / "TTF"
SRC_VAR = ROOT / "_source-serif" / "VAR"

OUT_DESKTOP = ROOT / "fonts" / "desktop"
OUT_WEB = ROOT / "fonts" / "web"
OUT_VAR = ROOT / "fonts" / "variable"

for d in (OUT_DESKTOP, OUT_WEB, OUT_VAR):
    d.mkdir(parents=True, exist_ok=True)

COPYRIGHT = (
    "Copyright 2014 - 2023 Adobe (http://www.adobe.com/). "
    "Modified by Frext Technologies (https://www.frexttech.in)."
)
LICENSE_TEXT = "This Font Software is licensed under the SIL Open Font License, Version 1.1."
LICENSE_URL = "http://scripts.sil.org/OFL"
VERSION_STR = "Version 4.005; Frext Serif 1.0.0"
VENDOR_URL = "https://www.frexttech.in"
MANUFACTURER = "Frext Technologies"
DESIGNER = "Frank Grießhammer (Source Serif 4); Frext Technologies (Frext Serif)"


def set_name(name_table, name_id: int, value: str):
    """Set a nameID for both Windows Unicode BMP (3,1,0x409) and Mac Roman (1,0,0)."""
    name_table.setName(value, name_id, 3, 1, 0x0409)
    # Remove Mac Roman duplicates if any to keep table clean, or set ASCII-safe
    name_table.removeNames(nameID=name_id, platformID=1)


def rebrand_name_table(font: TTFont, family: str, ribbi_family: str, ribbi_subfamily: str,
                       typo_subfamily: str, ps_name: str, full_name: str, is_var: bool = False):
    nt = font["name"]

    # Remove old records we are rewriting so no stray "Source Serif" remains
    for nid in (0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 25):
        nt.removeNames(nameID=nid)

    set_name(nt, 0, COPYRIGHT)
    set_name(nt, 1, ribbi_family)
    set_name(nt, 2, ribbi_subfamily)
    set_name(nt, 3, f"4.005;FRXT;{ps_name}")
    set_name(nt, 4, full_name)
    set_name(nt, 5, VERSION_STR)
    set_name(nt, 6, ps_name)
    set_name(nt, 8, MANUFACTURER)
    set_name(nt, 9, DESIGNER)
    set_name(nt, 11, VENDOR_URL)
    set_name(nt, 12, VENDOR_URL)
    set_name(nt, 13, LICENSE_TEXT)
    set_name(nt, 14, LICENSE_URL)
    set_name(nt, 16, family)
    set_name(nt, 17, typo_subfamily)

    if is_var:
        # PostScript font name prefix for variations
        set_name(nt, 25, "FrextSerif")

    # Update OS/2 vendor ID to FRXT
    if "OS/2" in font:
        font["OS/2"].achVendID = "FRXT"


def save_static(font: TTFont, stem: str, weight_class: int, is_italic: bool):
    if "OS/2" in font:
        font["OS/2"].usWeightClass = weight_class
        if is_italic:
            font["OS/2"].fsSelection |= (1 << 0)  # ITALIC
            font["OS/2"].fsSelection &= ~(1 << 6)  # clear REGULAR
        elif weight_class == 400:
            font["OS/2"].fsSelection |= (1 << 6)  # REGULAR
            font["OS/2"].fsSelection &= ~(1 << 0)  # clear ITALIC

    ttf_path = OUT_DESKTOP / f"{stem}.ttf"
    woff2_path = OUT_WEB / f"{stem}.woff2"

    font.flavor = None
    font.save(str(ttf_path))

    font.flavor = "woff2"
    font.save(str(woff2_path))
    print(f"Saved {ttf_path.name} ({ttf_path.stat().st_size:,} B) & {woff2_path.name} ({woff2_path.stat().st_size:,} B)")


def build_static_fonts():
    # Existing static Source Serif 4 fonts
    static_specs = [
        ("SourceSerif4-Regular.ttf",    "FrextSerif-Regular",        "Frext Serif",          "Regular",     "Regular",        "Frext Serif Regular",        400, False),
        ("SourceSerif4-It.ttf",         "FrextSerif-Italic",         "Frext Serif",          "Italic",      "Italic",         "Frext Serif Italic",         400, True),
        ("SourceSerif4-Semibold.ttf",   "FrextSerif-SemiBold",       "Frext Serif SemiBold", "Regular",     "SemiBold",       "Frext Serif SemiBold",       600, False),
        ("SourceSerif4-SemiboldIt.ttf", "FrextSerif-SemiBoldItalic", "Frext Serif SemiBold", "Italic",      "SemiBold Italic","Frext Serif SemiBold Italic",600, True),
        ("SourceSerif4-Bold.ttf",       "FrextSerif-Bold",           "Frext Serif",          "Bold",        "Bold",           "Frext Serif Bold",           700, False),
        ("SourceSerif4-BoldIt.ttf",     "FrextSerif-BoldItalic",     "Frext Serif",          "Bold Italic", "Bold Italic",    "Frext Serif Bold Italic",    700, True),
    ]

    for src_name, stem, ribbi_fam, ribbi_sub, typo_sub, full_name, wt, is_it in static_specs:
        font = TTFont(str(SRC_TTF / src_name))
        rebrand_name_table(font, "Frext Serif", ribbi_fam, ribbi_sub, typo_sub, stem, full_name, is_var=False)
        save_static(font, stem, wt, is_it)
        font.close()

    # Instantiate Medium (500) upright & italic from Variable fonts (opsz=16 for reading balance)
    med_specs = [
        ("SourceSerif4Variable-Roman.ttf",  "FrextSerif-Medium",       "Frext Serif Medium", "Regular", "Medium",        "Frext Serif Medium",        500, False),
        ("SourceSerif4Variable-Italic.ttf", "FrextSerif-MediumItalic", "Frext Serif Medium", "Italic",  "Medium Italic", "Frext Serif Medium Italic", 500, True),
    ]

    for src_name, stem, ribbi_fam, ribbi_sub, typo_sub, full_name, wt, is_it in med_specs:
        vf = TTFont(str(SRC_VAR / src_name))
        static_font = instancer.instantiateVariableFont(vf, {"wght": 500, "opsz": 16}, inplace=False)
        rebrand_name_table(static_font, "Frext Serif", ribbi_fam, ribbi_sub, typo_sub, stem, full_name, is_var=False)
        save_static(static_font, stem, wt, is_it)
        static_font.close()
        vf.close()


def build_variable_fonts():
    var_specs = [
        ("SourceSerif4Variable-Roman.ttf",  "FrextSerif-Variable",       "Regular", "Regular", "Frext Serif Variable"),
        ("SourceSerif4Variable-Italic.ttf", "FrextSerif-VariableItalic", "Italic",  "Italic",  "Frext Serif Variable Italic"),
    ]
    for src_name, stem, ribbi_sub, typo_sub, full_name in var_specs:
        vf = TTFont(str(SRC_VAR / src_name))
        rebrand_name_table(vf, "Frext Serif", "Frext Serif", ribbi_sub, typo_sub, stem, full_name, is_var=True)

        ttf_path = OUT_VAR / f"{stem}.ttf"
        woff2_path = OUT_VAR / f"{stem}.woff2"

        vf.flavor = None
        vf.save(str(ttf_path))

        vf.flavor = "woff2"
        vf.save(str(woff2_path))
        print(f"Saved {ttf_path.name} ({ttf_path.stat().st_size:,} B) & {woff2_path.name} ({woff2_path.stat().st_size:,} B)")
        vf.close()


if __name__ == "__main__":
    print("Building Frext Serif static fonts...")
    build_static_fonts()
    print("\nBuilding Frext Serif variable fonts...")
    build_variable_fonts()
    print("\nDone!")
