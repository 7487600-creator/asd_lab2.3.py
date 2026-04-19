import math
import itertools

ans1 = math.perm(20, 3)
print(f"Рівень 1: {ans1}")

ans2 = math.factorial(8) // (math.factorial(3) * math.factorial(3))
print(f"Рівень 2: {ans2}")

with open("combinations.txt", "w", encoding="utf-8") as f:
    for p in itertools.permutations(range(1, 21), 3):
        f.write(f"{p[0]} {p[1]} {p[2]}\n")
print("Рівень 3: комбінації записано у файл combinations.txt")
