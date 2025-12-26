import random
import matplotlib.pyplot as plt
from collections import Counter


def simulate_dice_rolls(rolls_count: int) -> tuple[Counter, list[int]]:
    """
    Simulates rolling two dice and calculates sums.

    Args:
        rolls_count: Number of rolls

    Returns:
        dict: Dictionary of sums and their counts
    """
    sums = []

    for _ in range(rolls_count):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        sums.append(total)

    sum_counts = Counter(sums)

    return sum_counts, sums


def calculate_probabilities(sum_counts: Counter, rolls_count: int) -> dict[int, float]:
    """
    Calculates probabilities for each sum.

    Args:
        sum_counts: Dictionary of sums and their counts
        rolls_count: Total number of rolls

    Returns:
        dict: Dictionary of sums and their probabilities (in percentages)
    """
    probabilities = {}
    for sum_value in range(2, 13):
        count = sum_counts.get(sum_value, 0)
        probability = (count / rolls_count) * 100
        probabilities[sum_value] = probability

    return probabilities


def analytical_probabilities() -> dict[int, float]:
    """
    Returns analytical probabilities of sums when rolling two dice.

    Returns:
        dict: Dictionary of sums and their analytical probabilities (in percentages)
    """
    analytical = {
        2: (1 / 36) * 100,
        3: (2 / 36) * 100,
        4: (3 / 36) * 100,
        5: (4 / 36) * 100,
        6: (5 / 36) * 100,
        7: (6 / 36) * 100,
        8: (5 / 36) * 100,
        9: (4 / 36) * 100,
        10: (3 / 36) * 100,
        11: (2 / 36) * 100,
        12: (1 / 36) * 100,
    }
    return analytical


def print_probability_table(
    mc_probs: dict[int, float], an_probs: dict[int, float]
) -> None:
    """
    Prints a probability table.

    Args:
        mc_probs: Probabilities from Monte Carlo method
        an_probs: Analytical probabilities
    """
    print("\n" + "=" * 70)
    print(
        f"{'Сума':<8} {'Монте-Карло':<15} {'Аналітична':<15} {'Різниця':<15} {'Відхилення':<10}"
    )
    print("=" * 70)

    for sum_value in range(2, 13):
        mc_prob = mc_probs.get(sum_value, 0)
        an_prob = an_probs[sum_value]
        diff = mc_prob - an_prob
        deviation = abs(diff / an_prob * 100) if an_prob > 0 else 0

        print(
            f"{sum_value:<8} {mc_prob:>6.2f}%       {an_prob:>6.2f}%       "
            f"{diff:>+7.2f}%       {deviation:>6.2f}%"
        )

    print("=" * 70)


def plot_probabilities(
    mc_probs: dict[int, float], an_probs: dict[int, float], rolls_count: int
) -> None:
    """
    Creates a comparison plot of probabilities.

    Args:
        mc_probs: Probabilities from Monte Carlo method
        an_probs: Analytical probabilities
        rolls_count: Number of rolls
    """
    sums = list(range(2, 13))
    mc_values = [mc_probs.get(s, 0) for s in sums]
    an_values = [an_probs[s] for s in sums]

    plt.figure(figsize=(12, 6))
    x = range(len(sums))
    width = 0.35

    plt.bar(
        [i - width / 2 for i in x],
        mc_values,
        width,
        label="Монте-Карло",
        color="skyblue",
        alpha=0.8,
    )
    plt.bar(
        [i + width / 2 for i in x],
        an_values,
        width,
        label="Аналітична",
        color="coral",
        alpha=0.8,
    )

    plt.xlabel("Сума на кубиках", fontsize=12)
    plt.ylabel("Ймовірність (%)", fontsize=12)
    plt.title(
        f"Порівняння ймовірностей сум при киданні двох кубиків\n"
        f"(Кількість симуляцій: {rolls_count:,})",
        fontsize=14,
        fontweight="bold",
    )
    plt.xticks(x, sums)
    plt.legend(fontsize=11)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("=== Завдання 7: Метод Монте-Карло для кидків кубиків ===\n")

    num_rolls = 100000

    print(f"Виконуємо симуляцію {num_rolls:,} кидків двох кубиків...")

    sum_counts, all_sums = simulate_dice_rolls(num_rolls)

    monte_carlo_probs = calculate_probabilities(sum_counts, num_rolls)
    analytical_probs = analytical_probabilities()

    print_probability_table(monte_carlo_probs, analytical_probs)

    plot_probabilities(monte_carlo_probs, analytical_probs, num_rolls)

    print(f"\nСтатистика симуляції:")
    print(f"  Загальна кількість кидків: {num_rolls:,}")
    print(f"  Середня сума: {sum(all_sums) / len(all_sums):.2f}")
    print(f"  Очікувана середня сума (аналітично): 7.00")

    total_deviation = 0
    for sum_value in range(2, 13):
        mc_prob = monte_carlo_probs.get(sum_value, 0)
        an_prob = analytical_probs[sum_value]
        deviation = abs(mc_prob - an_prob) / an_prob * 100 if an_prob > 0 else 0
        total_deviation += deviation

    avg_deviation = total_deviation / 11
    print(f"  Середнє відхилення від аналітичних значень: {avg_deviation:.2f}%")
