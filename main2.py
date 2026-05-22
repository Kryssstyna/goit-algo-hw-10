import random

try:
    import scipy.integrate as spi
except ImportError:
    spi = None


def f(x: float) -> float:
    """
    Функція, яку інтегруємо:
    f(x) = x^2
    """
    return x ** 2


def monte_carlo_integral(func, a: float, b: float, n: int = 100_000, seed: int = 42) -> float:
    """
    Обчислення визначеного інтеграла методом Монте-Карло.

    Формула:
    integral ≈ (b - a) * середнє значення f(x)
    """
    if n <= 0:
        raise ValueError("Кількість точок n має бути більшою за 0")

    random.seed(seed)

    total = 0

    for _ in range(n):
        x = random.uniform(a, b)
        total += func(x)

    return (b - a) * total / n


def analytical_integral_x_squared(a: float, b: float) -> float:
    """
    Аналітичне обчислення інтеграла від x^2:
    ∫x^2 dx = x^3 / 3
    """
    return (b ** 3 - a ** 3) / 3


if __name__ == "__main__":
    a = 0
    b = 2
    n = 100_000

    monte_carlo_result = monte_carlo_integral(f, a, b, n)
    analytical_result = analytical_integral_x_squared(a, b)

    print(f"Інтеграл методом Монте-Карло: {monte_carlo_result}")
    print(f"Аналітичний результат: {analytical_result}")
    print(f"Абсолютна похибка Монте-Карло: {abs(monte_carlo_result - analytical_result)}")

    if spi is not None:
        quad_result, quad_error = spi.quad(f, a, b)

        print(f"Результат quad: {quad_result}")
        print(f"Оцінка похибки quad: {quad_error}")
        print(f"Абсолютна різниця між Monte Carlo та quad: {abs(monte_carlo_result - quad_result)}")
    else:
        print("SciPy не встановлено, тому порівняння виконано з аналітичним результатом.")