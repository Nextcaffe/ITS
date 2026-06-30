"""
Логика учёта расходов: добавление расхода и подсчёт суммы.
Данные хранятся в памяти (список словарей) — без базы данных,
так как для минимальной версии (ДЗ 2) это не требуется.
"""

expenses = []


def add_expense(title: str, amount: float, category: str = "Без категории") -> dict:
    """
    Добавляет новый расход в список.
    Бросает ValueError, если данные некорректны.
    """
    if not title or not title.strip():
        raise ValueError("Название расхода не может быть пустым")

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        raise ValueError("Сумма расхода должна быть числом")

    if amount <= 0:
        raise ValueError("Сумма расхода должна быть больше нуля")

    expense = {
        "id": len(expenses) + 1,
        "title": title.strip(),
        "amount": amount,
        "category": category.strip() if category else "Без категории",
    }
    expenses.append(expense)
    return expense


def get_all_expenses() -> list:
    """Возвращает список всех добавленных расходов."""
    return expenses


def get_total() -> float:
    """Считает общую сумму всех расходов."""
    return round(sum(e["amount"] for e in expenses), 2)
