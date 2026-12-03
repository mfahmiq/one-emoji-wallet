# ENTRY-STATUS — One Emoji for Your Wallet Today

- **Bounty:** `u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9` — "$2, exactly ONE emoji showing what your wallet looks like today"
- **Deadline:** 2026-12-04T14:20Z
- **Entry fee:** none (free entry)
- **Repo:** mfahmiq/one-emoji-wallet
- **Status:** built, verified locally — NOT pushed, NOT submitted (submit HELD until Fahmi says "lanjut" in plain words)

## Champion

**💸 MONEY WITH WINGS** — the money is flying out of the wallet.

## Candidates

Twelve candidates, each a genuinely different wallet mood/angle — not variations of one idea:

| # | Emoji | Mood / angle | Wallet story |
|---|-------|--------------|--------------|
| 1 | 🪦 | Dead | The wallet is dead; bury it |
| 2 | 💸 | Money flying away | Cash growing wings and escaping |
| 3 | 🕳️ | Black hole | Everything poured in disappears into a hole |
| 4 | 🥀 | Wilting | The wallet is slowly dying, petal by petal |
| 5 | 😭 | Loudly crying | Crying over the losses |
| 6 | 🩸 | Bleeding | The portfolio is bleeding out |
| 7 | 🚀 | Mooning | To the moon — gains, hope, liftoff |
| 8 | 📉 | Crashing chart | The chart only goes down |
| 9 | 🧊 | Frozen | Frozen in fear / funds frozen solid |
| 10 | 💀 | Skull | Dead wallet, nothing left |
| 11 | 🫥 | Vanished | The wallet is gone — dotted outline, nothing inside |
| 12 | 🪫 | Drained | Battery empty — fully drained |

## Tournament

Format: sequential champion-defends. Candidate #1 starts as champion; each next candidate challenges the reigning champion; the winner of each match keeps the title. Eleven matches, judged against the published judge brief **in weight order**:

1. Shows what a wallet looks like today (an emoji that does not loses to any that does)
2. Funniest, sharpest comic hit on a wallet's mood
3. Most painfully accurate for what a wallet looks like today
4. Instantly understood by every trader as a wallet mood, no explanation
5. Exactly one single emoji and nothing else

### Match 1 — 🪦 (champion) vs 💸 (challenger) → 💸 wins, margin 2

Both show a dead-ish wallet, but 💸 is the funnier and more wallet-specific hit: a headstone could mark anything dead, while money with wings is unmistakably a wallet losing its cash. Criterion 4 also favours 💸 — every trader reads it instantly as "my money left".

### Match 2 — 💸 (champion) vs 🕳️ (challenger) → 💸 wins, margin 3

The black hole is a clever wallet metaphor (money vanishes into it), but it needs a beat of decoding — criterion 4. 💸 needs none: the money is visibly leaving. The comic hit lands faster and harder.

### Match 3 — 💸 (champion) vs 🥀 (challenger) → 💸 wins, margin 3

A wilted rose is poetic sadness, but it is not wallet-specific — criterion 1. It could be a dead plant, a failed romance, a bad day. 💸 is a wallet story and nothing else.

### Match 4 — 💸 (champion) vs 😭 (challenger) → 💸 wins, margin 2

😭 is generic sadness about anything; it fails criterion 1 as a wallet signal (it shows a feeling, not the wallet). 💸 shows the wallet itself losing money, and is funnier as a wallet mood than a crying face is.

### Match 5 — 💸 (champion) vs 🩸 (challenger) → 💸 wins, margin 2

"Bleeding" is real trader language and painfully accurate (criterion 3 is close), but a lone blood drop is ambiguous — injury, horror, anything red. 💸 is unmistakably money leaving, so it wins on criteria 1 and 4.

### Match 6 — 💸 (champion) vs 🚀 (challenger) → 💸 wins, margin 2

🚀 is the most instantly understood trader emoji there is — but it is hope, not what the wallet looks like *today*. The bounty asks for today's wallet, and the honest, painfully accurate answer for most wallets is money flying away. 💸 wins on criteria 2 and 3; 🚀 is also the most clichéd crypto emoji, so its comic hit is dulled by overuse.

### Match 7 — 💸 (champion) vs 📉 (challenger) → 💸 wins, margin 3

📉 shows the market, not the wallet — criterion 1. A chart going down is data; 💸 is the wallet's own money escaping, which is funnier and more personal. The chart also reads as analysis, not a mood.

### Match 8 — 💸 (champion) vs 🧊 (challenger) → 💸 wins, margin 3

"Frozen" is a clever double meaning (frozen in fear / funds frozen), but 🧊 alone reads first as cold or chill — it needs explanation, failing criterion 4. 💸 is direct: money, wings, gone.

### Match 9 — 💸 (champion) vs 💀 (challenger) → 💸 wins, margin 2

The strongest challenger so far. 💀 is a sharp dead-wallet joke and instantly understood. But a skull is generic death — it could be a dead trade, a dead coin, a dead day. 💸 is more wallet-specific (the money itself is the subject) and funnier as a wallet mood: the money didn't just die, it *left*. Criteria 1 and 2 decide it.

### Match 10 — 💸 (champion) vs 🫥 (challenger) → 💸 wins, margin 3

The dotted-line face is the cleverest entry — the wallet has vanished entirely. But cleverness is not the brief: obscurity for its own sake does not count, and many traders would not instantly read 🫥 as a wallet mood (criterion 4). 💸 needs no decoding.

### Match 11 — 💸 (champion) vs 🪫 (challenger) → 💸 wins, margin 2

"Drained" is a good wallet mood, but 🪫 reads first as a phone battery — criterion 1 is weaker, since the wallet is only implied by metaphor. 💸 is money, unmistakably, leaving unmistakably.

## Result

**Champion: 💸 MONEY WITH WINGS — 11 wins, 0 losses.** It beat every challenger on the brief's weight order, most often on criteria 1 (shows the wallet itself, not a feeling/market/metaphor) and 4 (instantly understood by every trader with zero decoding).

## Risk note

The rules state that an entry byte-identical to one of the 3 fixed house texts shares that text's rate and never enters the playoff. 💸 is the most obvious wallet emoji and could plausibly be one of the fixed texts. There is no way to verify this from outside; the tournament was judged purely on the published brief, and picking a weaker emoji on speculation would violate the quality bar. Champion stands.

## Verification

Run 2026-12-03 ~23:12 WIB, Python 3.12.3, `python3 main.py` twice with `MAKEFUN_OUTPUT_DIR` set to two separate temp dirs:

- Both runs printed `💸` to stdout.
- `cmp` of the two `entry.txt` files: **byte-identical**.
- `entry.txt` is 4 bytes, hex `f09f92b8` = UTF-8 encoding of U+1F4B8.
- Decodes as valid UTF-8 to exactly **1 character** (U+1F4B8 MONEY WITH WINGS).
- No trailing newline, no whitespace, no extra content in the file.
- Gate check: 1–280 chars, non-whitespace UTF-8 → valid (1 char).
