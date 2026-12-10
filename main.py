import os

RECIPE = """SAUVAGE AT HOME — DIY EAU DE TOILETTE (inspired-by, not the commercial one)

CONCENTRATE (6 ml oils; 20% of a 30 ml bottle):
Top — Calabrian bergamot EO, 60 drops (3.0 ml). Heart — Sichuan pepper EO, 12 drops (0.6 ml); lavender EO, 24 drops (1.2 ml); star anise EO, 6 drops (0.3 ml). Base — ambroxan 10% dilution, 20 drops (1.0 ml); vanilla absolute 10% dilution, 18 drops (0.9 ml).

MIX: in a clean 30 ml amber glass bottle, add base first, then heart, then top. Swirl gently.

MACERATE: seal; rest 2 weeks in a cool dark place, swirling once a week.

DILUTE: add 24 ml perfumer's alcohol (95%). Rest 3 more days. Final strength: 20% eau de toilette. Filter if cloudy.

SAFETY: patch test — 1 drop on inner forearm, wait 24 h before wearing. Alcohol is highly flammable: no flame or heat nearby. Mix in a ventilated room. Store sealed, cool and dark, away from children and pets. Never on broken skin; bergamot is phototoxic, so avoid sun on sprayed skin.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
