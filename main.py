import os

line = (
    "You sat on me to close me, dragged me home on one wheel, "
    "and have left me unopened by the door for six days."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
