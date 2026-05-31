class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self):
        return " -> ".join(str(x) for x in self.to_list())


# Реверсування списку


def reverse(ll):
    """Змінює посилання між вузлами, реверсуючи список"""
    prev = None
    current = ll.head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    ll.head = prev
    return ll


# Сортування вставками


def insertion_sort(ll):
    """Сортує однозв'язний список методом вставок."""
    sorted_head = None
    current = ll.head

    while current:
        next_node = current.next

        if sorted_head is None or sorted_head.data >= current.data:
            current.next = sorted_head
            sorted_head = current
        else:
            temp = sorted_head
            while temp.next and temp.next.data < current.data:
                temp = temp.next
            current.next = temp.next
            temp.next = current

        current = next_node

    ll.head = sorted_head
    return ll


# Злиття двох відсортованих списків


def merge_sorted(ll1, ll2):
    """Об'єднує два відсортованих списки в один відсортований."""
    dummy = Node(0)
    tail = dummy

    a = ll1.head
    b = ll2.head

    while a and b:
        if a.data <= b.data:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    tail.next = a if a else b

    result = LinkedList()
    result.head = dummy.next
    return result


# Перевірка

# Реверсування
ll = LinkedList()
for val in [1, 2, 3, 4, 5]:
    ll.append(val)
print("Оригінал:    ", ll)
reverse(ll)
print("Реверс:      ", ll)

# Сортування
ll2 = LinkedList()
for val in [4, 2, 7, 1, 9, 3]:
    ll2.append(val)
print("\nНесортований:", ll2)
insertion_sort(ll2)
print("Відсортований:", ll2)

# Злиття
a = LinkedList()
b = LinkedList()
for val in [1, 3, 5, 7]:
    a.append(val)
for val in [2, 4, 6, 8]:
    b.append(val)
print("\nСписок A:", a)
print("Список B:", b)
merged = merge_sorted(a, b)
print("Злитий:  ", merged)
