from typing import Any


class Node:
    """Node of a singly linked list"""

    def __init__(self, data: Any) -> None:
        self.data = data
        self.next: "Node" | None = None


class LinkedList:
    """Singly linked list"""

    def __init__(self) -> None:
        self.head: Node | None = None

    def append(self, data: Any) -> None:
        """Appends an element to the end of the list"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def display(self) -> list[Any]:
        """Displays the list"""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

    def to_list(self) -> list[Any]:
        """Converts the list to a Python list"""
        return self.display()


def reverse_linked_list(head: Node | None) -> Node | None:
    """
    Reverses a singly linked list by changing links between nodes.

    Args:
        head: Head of the list (Node)

    Returns:
        New head of the reversed list
    """
    prev = None
    current = head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    return prev


def insertion_sort_linked_list(head: Node | None) -> Node | None:
    """
    Sorts a singly linked list using insertion sort.

    Args:
        head: Head of the list (Node)

    Returns:
        Head of the sorted list
    """
    if not head or not head.next:
        return head

    dummy = Node(0)
    dummy.next = head
    current = head

    while current and current.next:
        if current.data <= current.next.data:
            current = current.next
        else:
            to_insert = current.next
            current.next = to_insert.next

            prev = dummy
            while prev.next.data < to_insert.data:
                prev = prev.next

            to_insert.next = prev.next
            prev.next = to_insert

    return dummy.next


def merge_sorted_lists(list1_head: Node | None, list2_head: Node | None) -> Node | None:
    """
    Merges two sorted singly linked lists into one sorted list.

    Args:
        list1_head: Head of the first sorted list (Node)
        list2_head: Head of the second sorted list (Node)

    Returns:
        Head of the merged sorted list
    """
    dummy = Node(0)
    tail = dummy

    while list1_head and list2_head:
        if list1_head.data <= list2_head.data:
            tail.next = list1_head
            list1_head = list1_head.next
        else:
            tail.next = list2_head
            list2_head = list2_head.next
        tail = tail.next

    if list1_head:
        tail.next = list1_head
    elif list2_head:
        tail.next = list2_head

    return dummy.next


def reverse_linked_list_wrapper(linked_list: LinkedList) -> LinkedList:
    """Wrapper for reversing a LinkedList"""
    linked_list.head = reverse_linked_list(linked_list.head)
    return linked_list


def sort_linked_list_wrapper(linked_list: LinkedList) -> LinkedList:
    """Wrapper for sorting a LinkedList"""
    linked_list.head = insertion_sort_linked_list(linked_list.head)
    return linked_list


def merge_linked_lists_wrapper(
    first_list: LinkedList, second_list: LinkedList
) -> LinkedList:
    """Wrapper for merging two LinkedLists"""
    merged_list = LinkedList()
    merged_list.head = merge_sorted_lists(first_list.head, second_list.head)
    return merged_list


if __name__ == "__main__":
    print("=== Завдання 1: Однозв'язний список ===\n")

    print("1. Тест реверсування списку:")
    test_list = LinkedList()
    for i in [1, 2, 3, 4, 5]:
        test_list.append(i)
    print(f"   Початковий список: {test_list.display()}")
    reverse_linked_list_wrapper(test_list)
    print(f"   Після реверсування: {test_list.display()}\n")

    print("2. Тест сортування списку:")
    unsorted_list = LinkedList()
    for i in [4, 2, 1, 5, 3]:
        unsorted_list.append(i)
    print(f"   Початковий список: {unsorted_list.display()}")
    sort_linked_list_wrapper(unsorted_list)
    print(f"   Після сортування: {unsorted_list.display()}\n")

    print("3. Тест об'єднання двох відсортованих списків:")
    first_sorted_list = LinkedList()
    for i in [1, 3, 5]:
        first_sorted_list.append(i)
    second_sorted_list = LinkedList()
    for i in [2, 4, 6]:
        second_sorted_list.append(i)
    print(f"   Перший список: {first_sorted_list.display()}")
    print(f"   Другий список: {second_sorted_list.display()}")
    merged_list = merge_linked_lists_wrapper(first_sorted_list, second_sorted_list)
    print(f"   Об'єднаний список: {merged_list.display()}\n")
