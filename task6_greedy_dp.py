items: dict[str, dict[str, int]] = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(
    food_items: dict[str, dict[str, int]], budget_limit: int
) -> tuple[list[str], int, int]:
    """
    Greedy algorithm for selecting food items maximizing calories-to-cost ratio.

    Args:
        food_items: Dictionary of food items with cost and calories
        budget_limit: Budget (maximum cost)

    Returns:
        tuple: (list of selected items, total calories, total cost)
    """
    items_with_ratio = []
    for item_name, item_info in food_items.items():
        item_ratio = item_info["calories"] / item_info["cost"]
        items_with_ratio.append((item_name, item_info["cost"], item_info["calories"], item_ratio))

    items_with_ratio.sort(key=lambda x: x[3], reverse=True)

    selected_items = []
    total_cost = 0
    total_calories = 0

    for item_name, cost, calories, _ in items_with_ratio:
        if total_cost + cost <= budget_limit:
            selected_items.append(item_name)
            total_cost += cost
            total_calories += calories

    return selected_items, total_calories, total_cost


def dynamic_programming(
    food_items: dict[str, dict[str, int]], budget_limit: int
) -> tuple[list[str], int, int]:
    """
    Dynamic programming algorithm for optimal food selection.

    Args:
        food_items: Dictionary of food items with cost and calories
        budget_limit: Budget (maximum cost)

    Returns:
        tuple: (list of selected items, total calories, total cost)
    """
    items_list = [
        (item_name, item_info["cost"], item_info["calories"]) for item_name, item_info in food_items.items()
    ]
    n = len(items_list)

    dp = [[0 for _ in range(budget_limit + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        item_name, cost, calories = items_list[i - 1]
        for w in range(budget_limit + 1):
            dp[i][w] = dp[i - 1][w]

            if w >= cost:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + calories)

    selected_items = []
    w = budget_limit
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            item_name, cost, calories = items_list[i - 1]
            selected_items.append(item_name)
            w -= cost

    selected_items.reverse()

    total_cost = sum(food_items[item]["cost"] for item in selected_items)
    total_calories = sum(food_items[item]["calories"] for item in selected_items)

    return selected_items, total_calories, total_cost


if __name__ == "__main__":
    print("Доступні страви:")
    print("-" * 50)
    for item_name, item_info in items.items():
        item_ratio = item_info["calories"] / item_info["cost"]
        print(
            f"  {item_name:12} - Вартість: {item_info['cost']:3}, "
            f"Калорії: {item_info['calories']:3}, "
            f"Співвідношення: {item_ratio:.2f}"
        )

    print("\n" + "=" * 50)

    budgets = [50, 100, 150]

    for budget in budgets:
        print(f"\nБюджет: {budget}")
        print("-" * 50)

        greedy_items, greedy_calories, greedy_cost = greedy_algorithm(items, budget)
        print(f"\nЖадібний алгоритм:")
        print(
            f"  Вибрані страви: {', '.join(greedy_items) if greedy_items else 'немає'}"
        )
        print(f"  Загальна калорійність: {greedy_calories}")
        print(f"  Загальна вартість: {greedy_cost}")

        dp_items, dp_calories, dp_cost = dynamic_programming(items, budget)
        print(f"\nДинамічне програмування:")
        print(f"  Вибрані страви: {', '.join(dp_items) if dp_items else 'немає'}")
        print(f"  Загальна калорійність: {dp_calories}")
        print(f"  Загальна вартість: {dp_cost}")

        print(f"\nПорівняння:")
        print(
            f"  Різниця в калорійності: {dp_calories - greedy_calories} "
            f"({'+' if dp_calories >= greedy_calories else ''}"
            f"{(dp_calories - greedy_calories) / greedy_calories * 100:.1f}%)"
        )
