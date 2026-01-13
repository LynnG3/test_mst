"""Тесты производительности TreeStore - демонстрация O(1) доступа."""
import time
from tree_store import TreeStore


def generate_tree(tree_size):
    """Генерирует простое дерево."""
    result = [{"id": 1, "parent": "root"}]
    for i in range(2, tree_size + 1):
        result.append({"id": i, "parent": i - 1})
    return result


def naive_get_item(data, item_id):
    """Наивная реализация O(n)."""
    for item in data:
        if item['id'] == item_id:
            return item
    return None


def measure(func, *args, n=1000):
    """Измеряет среднее время выполнения."""
    start = time.perf_counter()
    for _ in range(n):
        func(*args)
    return (time.perf_counter() - start) / n * 1000


# Генерация данных
sizes = [100, 1000, 10000]
print("Тест производительности TreeStore\n" + "=" * 50)

for size in sizes:
    items = generate_tree(size)
    ts = TreeStore(items)
    test_id = size // 2

    # Сравнение O(1) vs O(n)
    opt_time = measure(ts.get_item, test_id)
    naive_time = measure(naive_get_item, items, test_id)

    print(f"\nРазмер: {size}")
    print(f"  get_item: {opt_time:.4f} мс (O(1)) vs {naive_time:.4f} мс (O(n))")
    print(f"  Ускорение: {naive_time/opt_time:.0f}x")

# Тест масштабируемости
print("\n" + "=" * 50)
print("Масштабируемость (время не зависит от размера):")
print(f"{'Размер':<10} {'get_item (мс)':<15}")
print("-" * 30)

for size in [100, 500, 1000, 5000, 10000]:
    items = generate_tree(size)
    ts = TreeStore(items)
    time_ms = measure(ts.get_item, size // 2)
    print(f"{size:<10} {time_ms:<15.4f}")
