# Drawn faces

Pictures of button and pill faces, drawn for the Yanık Masası app's 2026-12 look. The app stretches each one to any width by keeping its two ends as drawn and stretching only the middle (a three-slice). The web kit keeps the gradient finish; these are for apps that draw pictures.

| File | Size (px) | End width (px) | Used for |
|---|---|---|---|
| `btn_hemen_oyna_kirmizi.png` | 820 × 252 | 120 | The red play banner's face |
| `btn_altin_dikdortgen.png` | 720 × 231 | 70 | Gold secondary buttons |
| `pill_cip_secili.png` | 718 × 184 | 96 | A chosen choice pill (the table price picker) |
| `pill_cip_secili_degil.png` | 718 × 184 | 96 | A choice pill not chosen |
| `ust_bar_pill_bos.png` | 492 × 128 | 66 | An empty pill in the top bar |

## Rules

- A drawn face keeps its meaning: red moves the player forward and gold is a secondary action, as with the gradient finish.
- Labels on a red face are `text-on-dark` with a `primary-lip` outline and drop. Labels on a gold face are `text-on-secondary` with a `secondary-sheen` edge under them.
- Never stretch the ends: only the middle third grows with the label.
- A face carries no text. The label is always live text on top of it, so it can be translated and never cut.
