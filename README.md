<div align="center">

# Frext Serif

**The official editorial serif typeface of Frext Technologies.**  
Crafted for calm, effortless long-form reading — engineered to pair seamlessly with [**Frext Sans**](https://github.com/frexttech/frext-sans).

[![License: OFL-1.1](https://img.shields.io/badge/License-OFL--1.1-111111?style=flat-square)](./OFL.txt)
[![Version](https://img.shields.io/badge/Version-1.0.0-111111?style=flat-square)](./package.json)
[![Weights](https://img.shields.io/badge/Weights-400%20–%20700%20+%20Italics-111111?style=flat-square)](#font-weights--styles)
[![Variable Font](https://img.shields.io/badge/Variable-wght%20%2B%20opsz-111111?style=flat-square)](#variable-font)

[Website](https://www.frexttech.in) · [Frext Sans](https://github.com/frexttech/frext-sans) · [Demo Preview](./demo/index.html) · [License](./LICENSE.md)

</div>

---

## Overview

**Frext Serif** is **Frext Technologies'** signature serif typeface for articles, documentation, pull quotes, and mobile reader modes across our ecosystem (including web apps, Next.js products, and Flutter apps).

It ships with **4 core reading weights** (`Regular 400`, `Medium 500`, `SemiBold 600`, `Bold 700`) with matching **true italics**, exported in both lightweight `.woff2` (web) and desktop `.ttf` (Flutter, Android, iOS, desktop) formats — plus full **Variable Fonts** supporting both weight (`wght`) and optical size (`opsz`) axes.

> Built from Adobe's **Source Serif 4** (`v4.005`) under the **SIL Open Font License 1.1**, cleanly rebranded and packaged by Frext Technologies.

---

## Font Weights & Styles

| Weight | Value | Normal | Italic | PostScript Prefix |
| :--- | :---: | :---: | :---: | :--- |
| **Regular** | `400` | `FrextSerif-Regular` | `FrextSerif-Italic` | `FrextSerif-Regular` |
| **Medium** | `500` | `FrextSerif-Medium` | `FrextSerif-MediumItalic` | `FrextSerif-Medium` |
| **SemiBold** | `600` | `FrextSerif-SemiBold` | `FrextSerif-SemiBoldItalic` | `FrextSerif-SemiBold` |
| **Bold** | `700` | `FrextSerif-Bold` | `FrextSerif-BoldItalic` | `FrextSerif-Bold` |

---

## Repository Structure

```text
frext-serif/
├── fonts/
│   ├── web/                       # Lightweight WOFF2 static fonts (Web / Next.js)
│   │   ├── FrextSerif-Regular.woff2
│   │   ├── FrextSerif-Italic.woff2
│   │   ├── FrextSerif-Medium.woff2
│   │   ├── FrextSerif-MediumItalic.woff2
│   │   ├── FrextSerif-SemiBold.woff2
│   │   ├── FrextSerif-SemiBoldItalic.woff2
│   │   ├── FrextSerif-Bold.woff2
│   │   └── FrextSerif-BoldItalic.woff2
│   ├── desktop/                   # Static TTF fonts (Flutter / Android / iOS)
│   │   ├── FrextSerif-Regular.ttf
│   │   ├── FrextSerif-Italic.ttf
│   │   ├── FrextSerif-Medium.ttf
│   │   ├── FrextSerif-MediumItalic.ttf
│   │   ├── FrextSerif-SemiBold.ttf
│   │   ├── FrextSerif-SemiBoldItalic.ttf
│   │   ├── FrextSerif-Bold.ttf
│   │   └── FrextSerif-BoldItalic.ttf
│   └── variable/                  # Variable TTF & WOFF2 (wght 200–900 + opsz)
│       ├── FrextSerif-Variable.ttf
│       ├── FrextSerif-Variable.woff2
│       ├── FrextSerif-VariableItalic.ttf
│       └── FrextSerif-VariableItalic.woff2
├── css/
│   ├── frext-serif.css            # Static @font-face declarations
│   └── frext-serif-variable.css   # Variable @font-face declarations
├── demo/
│   └── index.html                 # Light & true-black (#000000) pairing preview
├── scripts/
│   └── build_frext_serif.py       # Reproducible font build & rename script
├── LICENSE.md
├── OFL.txt
├── package.json
└── README.md
```

---

## Quick Start — Web

### 1. jsDelivr CDN (HTML)

Add the stylesheet to your `<head>`:

```html
<!-- Static weights + italics (recommended) -->
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/gh/frexttech/frext-serif@main/css/frext-serif.css"
/>
```

Or use the **Variable Font** stylesheet:

```html
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/gh/frexttech/frext-serif@main/css/frext-serif-variable.css"
/>
```

Apply it using the CSS custom property or helper class:

```css
.prose {
  font-family: var(--font-frext-serif);
}
```

```html
<article class="font-frext-serif">
  ...
</article>
```

### 2. React / Next.js

```tsx
import '@frexttech/frext-serif/css/frext-serif.css';
// or variable font:
import '@frexttech/frext-serif/css/frext-serif-variable.css';
```

---

## Flutter Setup

1. Copy the `.ttf` files from `fonts/desktop/` into your Flutter project's `assets/fonts/` folder.
2. Register the font family in `pubspec.yaml`:

```yaml
flutter:
  fonts:
    - family: FrextSerif
      fonts:
        - asset: assets/fonts/FrextSerif-Regular.ttf
          weight: 400
        - asset: assets/fonts/FrextSerif-Italic.ttf
          weight: 400
          style: italic
        - asset: assets/fonts/FrextSerif-Medium.ttf
          weight: 500
        - asset: assets/fonts/FrextSerif-MediumItalic.ttf
          weight: 500
          style: italic
        - asset: assets/fonts/FrextSerif-SemiBold.ttf
          weight: 600
        - asset: assets/fonts/FrextSerif-SemiBoldItalic.ttf
          weight: 600
          style: italic
        - asset: assets/fonts/FrextSerif-Bold.ttf
          weight: 700
        - asset: assets/fonts/FrextSerif-BoldItalic.ttf
          weight: 700
          style: italic
```

3. Use it in your widgets (e.g., Reader Mode):

```dart
Text(
  'Calm, editorial reading typography.',
  style: TextStyle(
    fontFamily: 'FrextSerif',
    fontSize: 18,
    height: 1.65,
  ),
)
```

---

## Pairing Guide: Frext Sans + Frext Serif

| Role | Typeface | CSS Variable |
| :--- | :--- | :--- |
| **UI, Navigation, Buttons, Labels, Metadata** | **Frext Sans** | `--font-frext` |
| **Long-form Reading, Articles, Reader Mode, Quotes** | **Frext Serif** | `--font-frext-serif` |

**Recommended reading scale:** `17px–19px` body size with `line-height: 1.65–1.75` and `max-width: 68ch` for optimal comfort across light and `#000000` true-black dark modes.

---

## Variable Font

The variable fonts in `fonts/variable/` include both **Weight (`wght`: 200–900)** and **Optical Size (`opsz`: 8–60)** axes, giving you smooth continuous scaling in modern browsers with `font-optical-sizing: auto;`.

---

## Attribution & License

- **Base Typeface:** [Source Serif 4](https://github.com/adobe-fonts/source-serif) (`v4.005`) by **Adobe** (designed by Frank Grießhammer).
- **Modified & Packaged by:** **Frext Technologies** ([www.frexttech.in](https://www.frexttech.in)).
- **License:** **SIL Open Font License, Version 1.1** — see [OFL.txt](./OFL.txt) and [LICENSE.md](./LICENSE.md).

---

<div align="center">
  Made with care by <strong>Frext Technologies</strong>
</div>
