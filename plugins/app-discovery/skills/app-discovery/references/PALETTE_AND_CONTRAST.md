# Palette and contrast reference

Read only when proposing Message 2 palettes. Offer three product-fitted palettes with a name, mood, best use, and four six-digit hex tokens: background, surface, text, and accent. Mark one recommendation. "More" reveals remaining moods from premium/luxury, vintage/retro, minimal, bold, and dark mode. Do not force all moods into the first proposal.

Check the selected palette's actual text/background pairs silently using WCAG relative luminance. Report PASS/FAIL, not a blanket compliance claim. Normal text requires 4.5:1; large text requires 3:1. Check both text on background and text on surface. If either fails, adjust the palette and recalculate before proposing it.

For each sRGB channel, divide by 255 and linearize: c/12.92 when c <= 0.04045, otherwise ((c+0.055)/1.055)^2.4. Relative luminance is 0.2126R + 0.7152G + 0.0722B. Contrast is (lighter luminance + 0.05)/(darker luminance + 0.05). Keep full precision for pass/fail and round only the displayed ratio. Do not imply that contrast alone proves accessibility; semantic colors, focus, keyboard, zoom, and screen-reader behavior need separate checks.
