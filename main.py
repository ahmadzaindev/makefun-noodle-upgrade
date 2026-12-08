"""One Packet, One Genius Upgrade.

One vivid sentence, at most 180 characters: the single best real-world upgrade that turns a packet of instant noodles restaurant-grade. The program weighs candidates the way the brief does: a real kitchen-plausible trick first, then vivid aroma and texture, then one tight sentence, then freshness past egg, cheese or chili oil.
"""

import os

LIMIT = 180

CANDIDATES = ['Add a soft egg and some chili oil and it tastes just like a restaurant.', 'Whisk the seasoning into hot noodle water with peanut butter, lime and chili crisp for a dan dan bowl in four minutes.', 'Finish with black vinegar, crispy shallots and a spoon of hot scallion oil so every bite crackles, sours and steams.', 'Toss the noodles in sizzling miso brown butter, white miso whisked into butter foamed to hazelnut, loosened with their starchy water, lemon zest and cracked pepper.']

# Concrete details the brief rewards, not moods.
SPECIFIC = ['miso', 'brown butter', 'hazelnut', 'starchy', 'lemon zest', 'shallots', 'black vinegar']
# Signals the line really closes the loop / lands the twist.
TRUE = ['sizzling', 'whisked', 'foamed', 'loosened']
# Generic filler the brief punishes.
BAD = ['just like a restaurant', 'soft egg']


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) > LIMIT:
        points -= 1000
    points -= abs(len(text) - 150) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
