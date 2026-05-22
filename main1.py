from timeit import timeit

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> dict[int, int]:
    """
    Жадібний алгоритм.
    Спочатку бере найбільші доступні номінали монет.
    """
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")

    result = {}

    for coin in COINS:
        count = amount // coin

        if count > 0:
            result[coin] = count
            amount -= coin * count

    return result


def find_min_coins(amount: int) -> dict[int, int]:
    """
    Алгоритм динамічного програмування.
    Знаходить мінімальну кількість монет для заданої суми.
    """
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")

    # dp[i] — мінімальна кількість монет для суми i
    dp = [float("inf")] * (amount + 1)

    # last_coin[i] — остання монета, використана для отримання суми i
    last_coin = [0] * (amount + 1)

    dp[0] = 0

    for current_amount in range(1, amount + 1):
        for coin in COINS:
            if coin <= current_amount:
                if dp[current_amount - coin] + 1 < dp[current_amount]:
                    dp[current_amount] = dp[current_amount - coin] + 1
                    last_coin[current_amount] = coin

    result = {}
    current_amount = amount

    while current_amount > 0:
        coin = last_coin[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return dict(sorted(result.items()))


if __name__ == "__main__":
    amount = 113

    print("Сума:", amount)
    print("Жадібний алгоритм:", find_coins_greedy(amount))
    print("Динамічне програмування:", find_min_coins(amount))

    test_amounts = [113, 1000, 10000]

    print("\nПорівняння часу виконання:")

    for test_amount in test_amounts:
        greedy_time = timeit(
            lambda: find_coins_greedy(test_amount),
            number=1000
        )

        dp_time = timeit(
            lambda: find_min_coins(test_amount),
            number=1000
        )

        print(f"\nСума: {test_amount}")
        print(f"Жадібний алгоритм: {greedy_time:.6f} сек.")
        print(f"Динамічне програмування: {dp_time:.6f} сек.")