from collections import deque



def stack_push(st: list, item) -> None:
    """Добавить элемент на вершину стека (O(1))."""
    st.append(item)


def stack_pop(st: list):
    """
    Снять верхний элемент стека и вернуть его.
    Если стек пуст — IndexError с понятным сообщением.
    """
    if not st:
        raise IndexError("pop from empty stack")
    return st.pop()


def stack_peek(st: list):
    """
    Вернуть верхний элемент без удаления.
    Если стек пуст — вернуть None.
    """
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """True, если стек пуст."""
    return len(st) == 0



def queue_enqueue(q: deque, item) -> None:
    """Добавить элемент в конец очереди (O(1))."""
    q.append(item)


def queue_dequeue(q: deque):
    """
    Взять элемент из начала очереди и вернуть его.
    Если очередь пуста — IndexError.
    """
    if not q:
        raise IndexError("dequeue from empty queue")
    return q.popleft()


def queue_peek(q: deque):
    """
    Вернуть первый элемент без удаления.
    Если очередь пуста — вернуть None.
    """
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """True, если очередь пуста."""
    return len(q) == 0



def is_balanced(s: str) -> bool:
    """
    Проверка правильности скобочной последовательности.
    Учитываются только (), [], {}. Остальные символы игнорируются.
    Решение — один проход со стеком.
    """
    pairs = {')': '(', ']': '[', '}': '{'}
    st: list = []

    for ch in s:
        if ch in '([{':
            stack_push(st, ch)
        elif ch in ')]}':
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)