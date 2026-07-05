class Node:
    def __init__(self, value) -> None:
        self.data = value
        self.next = None

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def is_empty(self) -> bool:
        return self.head is None

    def push(self, value) -> None:
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def append(self, value) -> None:
        new_node = Node(value)
        if self.is_empty():
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def delete_first(self):
        if self.is_empty():
            return None
        temp = self.head.data
        self.head = self.head.next
        return temp

    @staticmethod
    def delete_after(node: Node):
        if not node.next:
            return None
        temp = node.next.data
        node.next = node.next.next
        return temp

    def find(self, value) -> Node | None:
        if self.is_empty():
            return None
        temp = self.head
        while temp:
            if temp.data == value:
                return temp
        return None

    def length(self) -> int:
        count = 0
        temp = self.head
        while temp:
            count += 1
            temp = temp.next
        return count

    def print_list(self) -> None:
        print("HEAD ->", end=" ")
        temp = self.head
        while temp:
            print(temp.data,"->", end="")
            temp = temp.next
        print("NONE")

    def find_index(self, index) -> Node | None:
        count = 0
        temp = self.head
        while temp:
            if count == index:
                return temp
            if temp.next:
                temp = temp.next
            count += 1
        return None

    def get_sum(self) -> int:
        sum_of_list = 0
        temp = self.head
        while temp:
            sum_of_list += temp.data
            temp = temp.next
        return sum_of_list

    def split_list(self) -> tuple[LinkedList, LinkedList]:
        int_list = LinkedList()
        str_list = LinkedList()
        temp = self.head
        while temp:
            if isinstance(temp.data, int):
                int_list.append(temp.data)
            elif isinstance(temp.data, str):
                str_list.append(temp.data)
            temp = temp.next
        return int_list, str_list

    def add_list(self, other: LinkedList) -> None:
        if self.is_empty():
            self.head = other.head
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = other.head

    def is_go_up(self) -> bool:
        if self.is_empty():
            return True
        temp = self.head
        while temp.next:
            if temp.data > temp.next.data:
                return False
            temp = temp.next
        return True

    def remove_accord_value(self, value) -> None:
        if self.is_empty():
            return None
        temp = self.head
        while temp.next:
            if temp.next.data == value:
                temp.next = temp.next.next
            else:
                temp = temp.next
        if self.head.data == value:
            self.head = self.head.next
        return None

    def just_one(self):
        checked = []
        new_linked_list = LinkedList()
        temp = self.head
        while temp:
            if temp.data not in checked:
                new_linked_list.append(temp.data)
                checked.append(temp.data)
            temp = temp.next
        return new_linked_list

    def revers_list(self):
        temp = self.head
        prev = None
        while temp:
            n = temp.next
            temp.next = prev
            prev = temp
            temp = n
        return prev

    def find_middle(self):
        fast = self.head
        slow = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow