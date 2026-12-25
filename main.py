"""One Percent, One Last Line: the final words of a dying phone."""
import os

LAST_WORDS = "I'm dimming at 1%, so here's my will: photos to the cloud, 6 a.m. alarm cancelled, and my epitaph: 'They said they'd charge it later.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
    entry_file.write(LAST_WORDS)
