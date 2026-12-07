
"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ."""
        # Chuẩn hóa mã bài và tên bài
        code = code.strip().upper()
        title = title.strip()

        # Kiểm tra mã bài đã tồn tại chưa
        current = self.head

        while current is not None:
            current_code = current.value.split(" - ", 1)[0]

            if current_code == code:
                return f"Bài {code} đã có trong hàng chờ."

            current = current.next

        # Tạo node mới
        song = f"{code} - {title}"
        new_node = Node(song)

        # Nếu hàng chờ đang trống
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào sau node cuối
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

        return f"Đã thêm: {song}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát."""

        # Kiểm tra hàng chờ rỗng
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."

        # Lưu bài cần phát
        song = self.head.value

        # Di chuyển head sang node tiếp theo
        self.head = self.head.next

        self.size -= 1

        # Nếu vừa lấy bài cuối cùng
        if self.head is None:
            self.tail = None

        return f"Đang phát: {song}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ."""

        # Chuẩn hóa mã bài
        code = code.strip().upper()

        current = self.head
        previous = None

        # Duyệt tìm bài cần xóa
        while current is not None:
            current_code = current.value.split(" - ", 1)[0]

            if current_code == code:

                # Trường hợp 1: Xóa node đầu
                if previous is None:
                    self.head = current.next

                else:
                    # Trường hợp 2 và 3:
                    # Nối node trước với node sau của node bị xóa
                    previous.next = current.next

                # Nếu xóa node cuối, cập nhật lại tail
                if current == self.tail:
                    self.tail = previous

                self.size -= 1

                # Nếu danh sách trở thành rỗng
                if self.head is None:
                    self.tail = None

                return f"Đã bỏ: {current.value}"

            # Tiếp tục duyệt sang node tiếp theo
            previous = current
            current = current.next

        return f"Không tìm thấy bài {code} trong hàng chờ."

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ."""

        # Nếu hàng chờ rỗng
        if self.head is None:
            return ["Hàng chờ đang trống."]

        lines = []
        current = self.head
        index = 1

        # Duyệt danh sách và đánh số thứ tự
        while current is not None:
            lines.append(f"{index}. {current.value}")

            index += 1
            current = current.next

        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)
