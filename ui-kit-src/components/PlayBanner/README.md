The single largest control in a game's lobby: one tap seats the player at a table.

A wide faceted button: the same gradient, 2px gold border and lip as every other button, with pointed ends and a soft amber glow (`play-glow`). Full width of the screen gutter, at least 104px tall. The live dot before the player count uses `status-online`. The outline is drawn by `components/bundle.js`.

In an app that draws pictures, the banner may wear the drawn red face (`assets/Drawn faces/btn_hemen_oyna_kirmizi.png`), stretched only in its middle. Its label and meta line are then `text-on-dark` with a `primary-lip` outline and drop.

You provide: the label ("Hemen Oyna") and the live online count for the meta line. Hide the meta line when the count is unknown; don't show zero.

One per lobby, placed where the thumb reaches: directly above the bottom nav on phones. Decorative art (flames, cards) may sit at the two ends on wide screens only and must never cover the label.
