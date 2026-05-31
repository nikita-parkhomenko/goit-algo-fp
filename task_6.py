items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


# Жадібний алгоритм


def greedy_algorithm(items, budget):
    """
    Вибирає страви за спаданням співвідношення калорії/вартість,
    поки бюджет не вичерпається.
    """
    sorted_items = sorted(
        items.items(), key=lambda x: x[1]["calories"] / x[1]["cost"], reverse=True
    )

    chosen = []
    total_cost = 0
    total_calories = 0

    for name, data in sorted_items:
        if total_cost + data["cost"] <= budget:
            chosen.append(name)
            total_cost += data["cost"]
            total_calories += data["calories"]

    return chosen, total_cost, total_calories


# Динамічне програмування


def dynamic_programming(items, budget):
    """
    Задача про рюкзак: знаходить набір страв з максимальною
    калорійністю в межах бюджету методом ДП.
    """
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    calories = [items[n]["calories"] for n in names]
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost = costs[i - 1]
        cal = calories[i - 1]
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + cal)

    chosen = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(names[i - 1])
            w -= costs[i - 1]

    total_cost = sum(items[n]["cost"] for n in chosen)
    total_calories = dp[n][budget]

    return chosen, total_cost, total_calories


budget = 100

g_items, g_cost, g_cal = greedy_algorithm(items, budget)
d_items, d_cost, d_cal = dynamic_programming(items, budget)

print(f"Бюджет: {budget} грн\n")

print("Жадібний алгоритм:")
print(f"  Страви:      {g_items}")
print(f"  Витрати:     {g_cost} грн")
print(f"  Калорійність: {g_cal} ккал")

print("\nДинамічне програмування:")
print(f"  Страви:      {d_items}")
print(f"  Витрати:     {d_cost} грн")
print(f"  Калорійність: {d_cal} ккал")
