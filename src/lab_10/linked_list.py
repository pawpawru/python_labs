class Node:
    """Узел односвязного списка. Только конструктор."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next



def ll_from_list(values) -> Node | None:
    """Собрать список из обычного list. ll_from_list([]) → None."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def ll_to_list(head: Node | None) -> list:
    """Значения от головы к хвосту."""
    result = []
    current = head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result


def ll_length(head: Node | None) -> int:
    """Количество узлов, проходом от головы."""
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next
    return length


def ll_prepend(head: Node | None, value) -> Node:
    """Добавить элемент в начало за O(1). Возвращает новую голову."""
    return Node(value, head)


def ll_append(head: Node | None, value) -> Node:
    """
    Добавить элемент в конец. O(n) проходом от head.
    Возвращает голову (для пустого списка — новую).
    """
    new_node = Node(value)
    if head is None:
        return new_node

    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value) -> Node:
    """
    Вставить элемент по индексу idx.
    Допускается вставка в начало (idx == 0) и в конец (idx == length).
    При индексе вне диапазона [0, len] — IndexError.
    """
    length = ll_length(head)
    if idx < 0 or idx > length:
        raise IndexError(f"index {idx} out of range [0, {length}]")

    if idx == 0:
        return ll_prepend(head, value)

    current = head
    for _ in range(idx - 1):
        current = current.next

    current.next = Node(value, current.next)
    return head


def ll_remove(head: Node | None, value) -> Node | None:
    """
    Удалить первое вхождение значения value.
    Если значения нет — ValueError (как list.remove).
    Возвращает новую голову (может стать None).
    """
    if head is None:
        raise ValueError(f"{value!r} is not in list")

    if head.value == value:
        return head.next

    prev = head
    current = head.next
    while current is not None:
        if current.value == value:
            prev.next = current.next
            return head
        prev = current
        current = current.next

    raise ValueError(f"{value!r} is not in list")


def ll_reverse(head: Node | None) -> Node | None:
    """
    Развернуть список на месте, итеративно, тремя ссылками (prev / cur / nxt).
    Копировать значения в list и собирать заново — нельзя.
    """
    prev = None
    current = head
    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    """
    Строковое представление:
    [1] -> [2] -> [3] -> None
    для пустого списка — None
    """
    if head is None:
        return "None"

    parts = []
    current = head
    while current is not None:
        parts.append(f"[{current.value}]")
        current = current.next
    return " -> ".join(parts) + " -> None"