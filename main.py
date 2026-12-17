"""Writes the iced matcha latte recipe entry text."""
import os

RECIPE = (
    "Iced Matcha Latte, in grams\n"
    "2 g ceremonial matcha, 60 g water at 80C, 150 g cold milk, 5 g honey, 120 g ice.\n"
    "Whisk matcha with the 80C water in a W motion until glossy and lump-free. "
    "Fill a glass with ice, pour in milk and honey, stir once. "
    "Pour the matcha slowly over the back of a spoon so it layers on top.\n"
    "Tip: never use boiling water - 80C keeps the matcha sweet, not bitter; "
    "the 1:30 matcha-to-water ratio whisks smooth without clumps."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(len(RECIPE), "chars")
