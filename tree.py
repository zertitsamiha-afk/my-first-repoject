import random
import time
import os

def tree(height=10):
    ornaments = ["o", "*", "@", "+"]
    lines = []
    for i in range(height):
        row = ""
        for _ in range(2 * i + 1):
            row += random.choice(ornaments) if random.random() < 0.2 else "^"
        lines.append(row.center(2 * height))
    lines.append("|||".center(2 * height))
    lines.append("Merry Christmas!".center(2 * height))
    return "\n".join(lines)

while True:
    os.system("cls" if os.name == "nt" else "clear")
    print(tree())
    time.sleep(0.5)
