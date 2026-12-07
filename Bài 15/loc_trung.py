
"""Lọc bài trùng trong danh sách phát: danh sách liên kết đơn có head, tail, size; mỗi node giữ một mã bài."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    """Danh sách liên kết đơn có head, tail, size."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_last(self, value):
        node = Node(value)

        if self.head is None:
            self.head = node
        else:
            self.tail.next = node

        self.tail = node
        self.size += 1

    def to_text(self):
        parts = []
        current = self.head

        while current is not None:
            parts.append(current.value)
            current = current.next

        return " -> ".join(parts + ["None"])


def remove_duplicates(playlist):
    """
    Bỏ các bài trùng mã, giữ lần xuất hiện đầu tiên.
    Sử dụng hai vòng lặp, không dùng thêm bộ nhớ.
    Trả về số bài đã bỏ.
    """
    removed = 0
    current = playlist.head

    while current is not None:
        runner = current

        while runner.next is not None:

            if runner.next.value == current.value:
                # Gỡ node trùng khỏi danh sách
                duplicate = runner.next
                runner.next = duplicate.next

                # Nếu xóa node cuối, cập nhật tail
                if duplicate == playlist.tail:
                    playlist.tail = runner

                # Cập nhật số lượng bài
                playlist.size -= 1
                removed += 1

                # Không di chuyển runner để kiểm tra node mới
                # vừa được nối vào phía sau runner

            else:
                runner = runner.next

        current = current.next

    # Đảm bảo tail đúng khi danh sách rỗng
    if playlist.head is None:
        playlist.tail = None

    # Đảm bảo node cuối không trỏ đến node khác
    if playlist.tail is not None:
        playlist.tail.next = None

    return removed


def remove_duplicates_fast(playlist):
    """
    Bỏ bài trùng bằng set để ghi nhớ mã đã xuất hiện.
    Thời gian trung bình O(n).
    Trả về số bài đã bỏ.
    """
    removed = 0
    seen = set()

    current = playlist.head
    previous = None

    while current is not None:

        if current.value in seen:
            # Gỡ node trùng khỏi danh sách
            duplicate = current

            if previous is None:
                playlist.head = current.next
            else:
                previous.next = current.next

            # Nếu xóa node cuối, cập nhật tail
            if duplicate == playlist.tail:
                playlist.tail = previous

            playlist.size -= 1
            removed += 1

            # Chuyển sang node tiếp theo
            # Không di chuyển previous vì node hiện tại đã bị xóa
            current = current.next

        else:
            # Ghi nhớ mã bài đã xuất hiện
            seen.add(current.value)

            previous = current
            current = current.next

    # Cập nhật trạng thái danh sách
    if playlist.head is None:
        playlist.tail = None

    if playlist.tail is not None:
        playlist.tail.next = None

    return removed


if __name__ == "__main__":

    # Các bộ dữ liệu dùng để kiểm chứng
    test_cases = [
        [],
        ["ZM001"],
        ["ZM001", "ZM001"],
        ["ZM001", "ZM001", "ZM001"],
        ["ZM001", "ZM002", "ZM001"],
        ["ZM001", "ZM002", "ZM002", "ZM002"],
        ["ZM001", "ZM002", "ZM003", "ZM003"],
    ]

    for index, codes in enumerate(test_cases, start=1):

        print(f"\n===== BỘ DỮ LIỆU {index} =====")

        playlist = Playlist()

        for code in codes:
            playlist.add_last(code)

        print("Trước khi lọc:", playlist.to_text())

        removed = remove_duplicates(playlist)

        print("Số bài đã bỏ:", removed)
        print("Sau khi lọc:", playlist.to_text())
        print("Size:", playlist.size)

        if playlist.tail is None:
            print("Tail: None")
        else:
            print("Tail:", playlist.tail.value)

        # Thử thêm bài mới sau khi lọc
        playlist.add_last("ZM999")

        print("Sau khi thêm ZM999:", playlist.to_text())
        print("Size sau khi thêm:", playlist.size)
