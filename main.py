import os

ENTRY = "★★☆☆☆ Hoards 400 potions for a 'harder boss,' dies to a tutorial slime, then skips my death cutscene like I embarrassed him."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
