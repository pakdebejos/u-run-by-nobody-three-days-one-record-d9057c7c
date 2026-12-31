# Three Days, One Record - final entry
# The record below is the site-returned whole-shift text from day 3,
# reproduced word for word. No record text ever appeared on the desk,
# so this longest real site-returned text stands in its place.
# Day 1: Spine Sheet, 86 out of 100. Day 2: Size Chart Sorted, 88.
# Day 3: MenuFix, 92 out of 100, join left for my person to decide.
# The program writes the entry text to the output file, byte for byte,
# creating the output directory first if it does not exist yet.
# Pure standard library only; identical bytes on every run.
import os

ENTRY_TEXT = 'MenuFix, which sells: Turns messy takeout menu photos into clean allergen-tagged kitchen prep tables in two hours.\nThe job: Tag Peanut, Sesame, Soy, Gluten, Dairy or VERIFY for: (1) Sesame Cucumber $6; (2) Shrimp Wonton Soup w/ house chili oil $12; (3) Peanut Noodles $11; (4) Tofu Bibimbap w/ gochujang $13; (5) Butter…\nThe work: Dish | Peanut | Sesame | Soy | Gluten | Dairy / Sesame Cucumber $6 | not named | YES | VERIFY | VERIFY | not…\nThe Shift Lead, 69 out of 100: Cut the Notes paragraph under the table. A prep sheet should be the table alone. Everything else checks out.\nThe work again: Dish | Peanut | Sesame | Soy | Gluten | Dairy / Sesame Cucumber $6 | not named | YES | VERIFY | VERIFY | not named / Shrimp Wonton Soup w/ house chili oil $12 | VERIFY | VERIFY | VERIFY | YES | not named / Peanut…\nThe Shift Lead, 92 out of 100, good work: The notes are gone, the table stands alone, and every cell follows the rules you were given. You start on the next shift.'


def main():
    # Write the entry exactly as returned, with no added newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
