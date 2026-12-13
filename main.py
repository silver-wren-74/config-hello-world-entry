import os

LINE = "I gave hello world 400 lines of config, feature flags, and an off-switch; it just said hello."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
