# Palette and contrast reference

Use this reference for Stage 2. The five options must be meaningfully different, fitted to the product, and expressed as concrete tokens rather than vague color names.

## Mandatory mood coverage and research

Every Stage 2 set must contain exactly five options, one for each mood below. Keep all five even when the product is utilitarian; adapt the expression to the product and audience rather than replacing a mood.

1. **Premium/luxury** — restrained, refined materials/tones and deliberate accent use.
2. **Vintage/retro** — era-inspired or heritage cues, with legible contemporary contrast.
3. **Minimal** — restrained palette, low visual noise, and clear hierarchy.
4. **Bold** — confident saturation or contrast with disciplined semantic color use.
5. **Dark mode** — genuinely dark background/surfaces with accessible foreground and muted text; do not simply invert a light palette.

If web search is available, base the options on current design trends and real examples from relevant products or brands. Cite those examples and state the date checked. If web search is unavailable, explicitly say the proposals come from general knowledge; do not imply that trend research or example verification was performed.

## Palette proposal format

For each of exactly five options, provide:

- **Name and mood:** short style description connected to the product and audience.
- **Best use:** the product type or experience the palette supports.
- **Tokens:** at minimum background, surface, text, muted_text, primary, and accent, each with a six-digit hex code.
- **Contrast results:** the actual foreground/background pairs tested, their calculated ratios, and whether each passes normal or large-text WCAG AA.
- **Caveat:** note where semantic colors, borders, charts, or dark-mode tokens still need separate checks.

Do not use the accent color as body text on a background unless that exact combination passes. Check hover, disabled, placeholder, badge, error, and success text separately when those states are proposed.

## WCAG contrast calculation

Convert each sRGB channel from 8-bit hex to the 0–1 range. Linearize each channel:

~~~text
c = channel / 255
linear(c) = c / 12.92                    when c <= 0.04045
linear(c) = ((c + 0.055) / 1.055) ^ 2.4 otherwise
~~~

Relative luminance:

~~~text
L = 0.2126 * Rlinear + 0.7152 * Glinear + 0.0722 * Blinear
~~~

Contrast ratio:

~~~text
ratio = (max(L1, L2) + 0.05) / (min(L1, L2) + 0.05)
~~~

Thresholds to apply:

- **4.5:1** minimum for normal text.
- **3:1** minimum for large text (at least 24 CSS px regular or about 18.66 CSS px bold).
- Do not treat large-text thresholds as applying to small labels or UI text.

## Reproducible Python calculator

Run this calculation for every foreground/background pair. Keep full precision for the pass/fail comparison and round only the displayed ratio.

~~~python
def relative_luminance(hex_color: str) -> float:
    value = hex_color.removeprefix("#")
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got {hex_color!r}")
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]

    def linear(channel: float) -> float:
        if channel <= 0.04045:
            return channel / 12.92
        return ((channel + 0.055) / 1.055) ** 2.4

    red, green, blue = (linear(channel) for channel in channels)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast_ratio(foreground: str, background: str) -> float:
    first = relative_luminance(foreground)
    second = relative_luminance(background)
    lighter, darker = max(first, second), min(first, second)
    return (lighter + 0.05) / (darker + 0.05)


pairs = [
    ("#0F172A", "#FFFFFF"),  # foreground, background
    ("#334155", "#F8FAFC"),
]
for foreground, background in pairs:
    ratio = contrast_ratio(foreground, background)
    print(f"{foreground} on {background}: {ratio:.2f}:1")
~~~

## Reporting and correction

List each tested pair as foreground on background — N.NN:1 — PASS/FAIL (normal/large text). If a pair fails, adjust one or both tokens and calculate again. Never report a palette as WCAG-compliant based on a single pair: name exactly which combinations were checked. Contrast calculations do not replace keyboard, focus, semantics, zoom, or screen-reader checks.

Use the normative WCAG 2.2 Understanding Success Criterion 1.4.3 page for interpretation: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
