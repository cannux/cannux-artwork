# ASCII art

Text versions of the Cannux maple leaf and name for terminals. They are installed in `/usr/share/cannux/ascii/`.

| File | Size | Used for |
| --- | --- | --- |
| `logo.txt` | 34 columns × 16 lines | The logo `fastfetch` shows next to system information |
| `small-logo.txt` | 20 columns × 9 lines | The same logo for narrow terminals |
| `banner.txt` | 56 columns × 7 lines | The text-console login banner, above the login prompt (planned) |

The maple leaf is Cannux's own, the one from the plaid wallpapers. Tuque has too much detail to work as text, so he appears in the pictures instead.

## Colours

`logo.txt` and `small-logo.txt` use fastfetch's colour markers: `$1`, `$2`, `$3` switch to colours 1, 2 and 3 for the text that follows. Each line starts with `$1`, so the whole leaf is drawn in colour 1. The colours are set where the logo is configured:

| Marker | Colour |
| --- | --- |
| `$1` | Red: the maple leaf |
| `$2` | White (not used yet) |
| `$3` | Yellow (not used yet) |

`banner.txt` must not use colour markers: the login banner is plain text. It also can't contain a backslash (`\`), which the login banner treats as a special code. Use `/`, `|` or other characters instead.

## Rules

- Plain ASCII only (no accents or box-drawing characters), so it looks the same in every terminal.
- No tabs: use spaces.
- No trailing spaces or blank lines.
- At most 60 columns wide; the banner at most 8 lines tall.
- The files are shown exactly as they are, so they hold only the art: notes like these belong in this README.
