from tree_store import TreeStore

# Тестовые данные
items = [
    {"id": 1, "parent": "root"},
    {"id": 2, "parent": 1, "type": "test"},
    {"id": 3, "parent": 1, "type": "test"},
    {"id": 4, "parent": 2, "type": "test"},
    {"id": 5, "parent": 2, "type": "test"},
    {"id": 6, "parent": 2, "type": "test"},
    {"id": 7, "parent": 4, "type": None},
    {"id": 8, "parent": 4, "type": None}
]

ts = TreeStore(items)

# Тестирование методов
print("get_all():")
print(ts.get_all())
print()

print("get_item(7):")
print(ts.get_item(7))
print()

print("get_children(4):")
print(ts.get_children(4))
print()

print("get_children(5):")
print(ts.get_children(5))
print()

print("get_all_parents(7):")
print(ts.get_all_parents(7))
print()
