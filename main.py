import os

line = "Out of office until Monday: I have promoted the houseplant to manager, eaten the emergency treats, and will review your email by sitting on it."

print(line)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
