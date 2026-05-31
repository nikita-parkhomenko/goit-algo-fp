import random
import matplotlib.pyplot as plt

# Симуляція

NUM_ROLLS = 1_000_000

counts = {s: 0 for s in range(2, 13)}

for _ in range(NUM_ROLLS):
    roll = random.randint(1, 6) + random.randint(1, 6)
    counts[roll] += 1

mc_probs = {s: counts[s] / NUM_ROLLS for s in range(2, 13)}

# Аналітичні ймовірності

analytical = {
    2: 1 / 36,
    3: 2 / 36,
    4: 3 / 36,
    5: 4 / 36,
    6: 5 / 36,
    7: 6 / 36,
    8: 5 / 36,
    9: 4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}

# Таблиця

print(f"{'Сума':>5} | {'Монте-Карло':>12} | {'Аналітично':>12} | {'Відхилення':>12}")
print("-" * 50)
for s in range(2, 13):
    mc = mc_probs[s] * 100
    an = analytical[s] * 100
    diff = abs(mc - an)
    print(f"{s:>5} | {mc:>11.2f}% | {an:>11.2f}% | {diff:>11.4f}%")

# Графік

sums = list(range(2, 13))
mc_vals = [mc_probs[s] * 100 for s in sums]
an_vals = [analytical[s] * 100 for s in sums]

x = range(len(sums))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(
    [i - width / 2 for i in x], mc_vals, width, label="Монте-Карло", color="steelblue"
)
ax.bar(
    [i + width / 2 for i in x],
    an_vals,
    width,
    label="Аналітично",
    color="orange",
    alpha=0.7,
)

ax.set_xticks(list(x))
ax.set_xticklabels(sums)
ax.set_xlabel("Сума двох кубиків")
ax.set_ylabel("Імовірність (%)")
ax.set_title(f"Метод Монте-Карло vs Аналітика ({NUM_ROLLS:,} кидків)")
ax.legend()
plt.tight_layout()
plt.show()
