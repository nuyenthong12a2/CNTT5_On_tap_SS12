"""Phần 1 (AI-0): thư viện cấu trúc dữ liệu tuyến tính của VoltGo.

LinkedQueue và LinkedStack lưu dữ liệu bằng các Node nối nhau; không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. List các giá trị từ đầu đến cuối hàng."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        nut = Node(value)
        if self.tail is None:
            self.head = self.tail = nut
        else:
            self.tail.next = nut
            self.tail = nut
        self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        return self._size

    def roi_hang(self, value):
        truoc = None
        nut = self.head
        while nut is not None:
            if nut.value == value:
                if truoc is None:
                    self.head = nut.next
                else:
                    truoc.next = nut.next
                if nut is self.tail:
                    self.tail = truoc
                self._size -= 1
                return True
            truoc = nut
            nut = nut.next
        return False


class LinkedStack:
    """Ngăn xếp: thêm và lấy ở đầu danh sách liên kết (head là đỉnh)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def push(self, value):
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def size(self):
        return self._size

    def clear(self):
        self.head = None
        self._size = 0
