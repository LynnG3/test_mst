class TreeStore:
    """
    Класс для работы с древовидной структурой данных.
    Обеспечивает быстрый доступ к элементам через предварительную индексацию.
    """

    def __init__(self, items):
        """
        Инициализация класса с массивом элементов.

        Args:
            items: Массив словарей с полями 'id' и 'parent'
        """
        # Сохраняет исходный массив
        self._items = items

        # Словарь для O(1) доступа к элементам по id
        self._items_by_id = {item['id']: item for item in items}

        # Словарь для O(1) доступа к дочерним элементам по parent_id
        # Ключ - id родителя, значение - список дочерних элементов
        self._children_by_parent_id = {}
        for item in items:
            parent_id = item.get('parent')
            if parent_id not in self._children_by_parent_id:
                self._children_by_parent_id[parent_id] = []
            self._children_by_parent_id[parent_id].append(item)

    def get_all(self):
        """
        Возвращает изначальный массив элементов.

        Returns:
            list: Исходный массив элементов
        """
        return self._items

    def get_item(self, id):
        """
        Возвращает объект элемента по его id.

        Args:
            id: Идентификатор элемента

        Returns:
            dict: Объект элемента или None, если элемент не найден
        """
        return self._items_by_id.get(id)

    def get_children(self, id):
        """
        Возвращает массив дочерних элементов для указанного id.

        Args:
            id: Идентификатор родительского элемента

        Returns:
            list: Массив дочерних элементов или пустой массив, если дочерних нет
        """
        return self._children_by_parent_id.get(id, [])

    def get_all_parents(self, id):
        """
        Возвращает массив цепочки родительских элементов от указанного элемента до корня.

        Args:
            id: Идентификатор элемента

        Returns:
            list: Массив родительских элементов в порядке от ближайшего родителя к корню
        """
        parents = []
        current_item = self._items_by_id.get(id)

        if current_item is None:
            return parents

        parent_id = current_item.get('parent')
        while parent_id is not None and parent_id != 'root':
            parent_item = self._items_by_id.get(parent_id)
            if parent_item is None:
                break
            parents.append(parent_item)
            parent_id = parent_item.get('parent')

        return parents
