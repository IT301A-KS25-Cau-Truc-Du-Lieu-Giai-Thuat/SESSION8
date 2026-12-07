# PHÂN TÍCH BÀI TẬP – SESSION 07 EX09
## Xây dựng hàng chờ phát nhạc bằng danh sách liên kết đơn

## 1. Phân tích Input / Output

### 1.1. Hàm add_song(code, title)

**Input:**
- `code`: Chuỗi ký tự (`str`), mã bài hát.
- `title`: Chuỗi ký tự (`str`), tên bài hát.

**Xử lý:**
1. Xóa khoảng trắng ở hai đầu bằng `strip()`.
2. Chuyển mã bài thành chữ hoa bằng `upper()`.
3. Duyệt danh sách để kiểm tra mã bài đã tồn tại chưa.
4. Nếu mã đã tồn tại, không thêm node mới.
5. Nếu chưa tồn tại, tạo node mới và nối vào cuối danh sách.

**Output:**
- Thành công: `"Đã thêm: ZM001 - Bình minh trên phố"`
- Trùng mã: `"Bài ZM001 đã có trong hàng chờ."`

### 1.2. Hàm play_next()

**Input:**
- Không có tham số đầu vào ngoài `self`.

**Xử lý:**
1. Kiểm tra hàng chờ có rỗng không.
2. Nếu rỗng, trả về thông báo.
3. Lưu giá trị của node đầu tiên.
4. Di chuyển `head` sang node tiếp theo.
5. Giảm `size` đi 1.
6. Nếu danh sách rỗng sau khi lấy bài, cập nhật `tail = None`.

**Output:**
- Có bài: `"Đang phát: ZM001 - Bình minh trên phố"`
- Không có bài: `"Hàng chờ đang trống, không có bài để phát."`

### 1.3. Hàm remove_song(code)

**Input:**
- `code`: Chuỗi ký tự (`str`), mã bài cần xóa.

**Xử lý:**
1. Xóa khoảng trắng và chuyển mã thành chữ hoa.
2. Khởi tạo hai biến:
   - `current`: Node đang được kiểm tra.
   - `previous`: Node đứng trước `current`.
3. Duyệt danh sách để tìm mã bài cần xóa.
4. Nếu tìm thấy, điều chỉnh liên kết giữa các node.
5. Nếu xóa node cuối, cập nhật lại `tail`.
6. Giảm `size` đi 1.
7. Nếu không tìm thấy, giữ nguyên danh sách.

**Output:**
- Tìm thấy: `"Đã bỏ: ZM003 - Đường về nhà"`
- Không tìm thấy: `"Không tìm thấy bài ZM999 trong hàng chờ."`

### 1.4. Hàm to_lines()

**Input:**
- Không có tham số đầu vào ngoài `self`.

**Xử lý:**
1. Kiểm tra danh sách có rỗng không.
2. Nếu rỗng, trả về list chứa `"Hàng chờ đang trống."`.
3. Nếu có bài, duyệt từ `head` đến `None`.
4. Đánh số thứ tự từ 1.
5. Thêm từng dòng vào list kết quả.

**Output:**
- Một list các chuỗi đã được đánh số theo thứ tự phát.
- Nếu rỗng: `["Hàng chờ đang trống."]`.

---

## 2. Đề xuất giải pháp

Sử dụng danh sách liên kết đơn (Singly Linked List).

Mỗi node gồm:
- `value`: Lưu mã bài và tên bài.
- `next`: Trỏ đến node tiếp theo.

Lớp PlayQueue quản lý ba thuộc tính:

| Thuộc tính | Ý nghĩa |
|---|---|
| head | Node đầu tiên, bài sẽ phát tiếp theo |
| tail | Node cuối cùng trong hàng chờ |
| size | Số lượng bài đang chờ |

### 2.1. Cách thêm bài

Khi thêm bài mới:
- Nếu danh sách rỗng: `head` và `tail` cùng trỏ đến node mới.
- Nếu danh sách đã có bài: Cho `tail.next` trỏ đến node mới, sau đó cập nhật `tail` thành node mới.
- Tăng `size` lên 1.

Việc kiểm tra mã trùng cần duyệt danh sách trước khi thêm.

### 2.2. Cách xóa bài

Khi duyệt danh sách, cần sử dụng hai biến:

- `current`: Node đang kiểm tra.
- `previous`: Node đứng ngay trước `current`.

Có ba trường hợp:

**Trường hợp 1: Xóa node đầu**

Ban đầu:

```text
head
 |
 v
[A] -> [B] -> [C] -> None
```

Sau khi xóa A:

```text
head
 |
 v
[B] -> [C] -> None
```

Cập nhật:

```python
head = current.next
```

**Trường hợp 2: Xóa node giữa**

Ban đầu:

```text
head
 |
 v
[A] -> [B] -> [C] -> None
         ^
       current
```

Sau khi xóa B:

```text
head
 |
 v
[A] --------> [C] -> None
```

Cập nhật:

```python
previous.next = current.next
```

**Trường hợp 3: Xóa node cuối**

Ban đầu:

```text
head
 |
 v
[A] -> [B] -> [C] -> None
                ^
              tail
```

Sau khi xóa C:

```text
head
 |
 v
[A] -> [B] -> None
         ^
        tail
```

Cập nhật:

```python
previous.next = current.next
tail = previous
```

Đây là trường hợp quan trọng vì nếu không cập nhật `tail`, khi thêm bài mới có thể nối nhầm vào node đã bị xóa.

Nếu xóa node duy nhất trong danh sách, cả `head` và `tail` phải được cập nhật thành `None`.

---

## 3. Thiết kế thuật toán

### 3.1. Thuật toán add_song(code, title)

```text
Bước 1: Chuẩn hóa code và title.
       code = code.strip().upper()
       title = title.strip()

Bước 2: Duyệt danh sách từ head.
       Nếu mã bài đã tồn tại:
           Trả về thông báo trùng mã.

Bước 3: Tạo node mới chứa code và title.

Bước 4: Kiểm tra danh sách:
       Nếu danh sách rỗng:
           head = node mới
           tail = node mới
       Ngược lại:
           tail.next = node mới
           tail = node mới

Bước 5: Tăng size lên 1.

Bước 6: Trả về thông báo thêm thành công.
```

### 3.2. Thuật toán remove_song(code)

```text
Bước 1: Chuẩn hóa mã bài.
       code = code.strip().upper()

Bước 2: Khởi tạo:
       current = head
       previous = None

Bước 3: Duyệt danh sách:
       Trong khi current khác None:

           Nếu mã bài của current trùng code:

               Nếu previous là None:
                   head = current.next
               Ngược lại:
                   previous.next = current.next

               Nếu current là tail:
                   tail = previous

               Giảm size đi 1.

               Nếu head là None:
                   tail = None

               Trả về thông báo đã bỏ bài.

           previous = current
           current = current.next

Bước 4: Nếu duyệt hết danh sách:
       Trả về thông báo không tìm thấy bài.
```

---

## 4. Phân tích độ phức tạp Big-O

Gọi `n` là số bài hát hiện có trong hàng chờ.

| Chức năng | Thời gian | Giải thích |
|---|---|---|
| add_song() | O(n) | Phải duyệt danh sách để kiểm tra mã trùng |
| play_next() | O(1) | Chỉ cập nhật head và size |
| remove_song() | O(n) | Có thể phải duyệt toàn bộ danh sách |
| to_lines() | O(n) | Phải duyệt tất cả node để tạo danh sách hiển thị |

### Phân tích bộ nhớ

- `add_song()`: O(1) bộ nhớ phụ cho node mới.
- `play_next()`: O(1) bộ nhớ phụ.
- `remove_song()`: O(1) bộ nhớ phụ.
- `to_lines()`: O(n) bộ nhớ cho list kết quả.

---

## 5. Kết luận

Sử dụng danh sách liên kết đơn giúp quản lý hàng chờ phát nhạc hiệu quả.

Ưu điểm:
- Thêm bài vào cuối hàng chờ trong O(1) sau khi kiểm tra trùng mã.
- Lấy bài ở đầu hàng chờ trong O(1).
- Có thể xóa bài bất kỳ bằng cách điều chỉnh liên kết giữa các node.
- Không cần dịch chuyển các phần tử như khi sử dụng list Python.

Các thuộc tính `head`, `tail` và `size` luôn phải được cập nhật chính xác sau mỗi thao tác để đảm bảo cấu trúc danh sách liên kết hoạt động đúng.