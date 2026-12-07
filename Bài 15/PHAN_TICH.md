# PHÂN TÍCH BÀI TẬP – SESSION 07 EX09
## Lọc bài trùng trong danh sách phát

### 1. Phân tích lỗi của mã AI

Hàm `remove_duplicates()` ban đầu sử dụng hai vòng lặp để tìm và xóa các bài trùng, nhưng có 3 lỗi:

**Lỗi 1: Bỏ sót bài trùng liền kề**

Dòng gây lỗi:

```python
runner = runner.next
```

Sau khi xóa một node, chương trình vẫn di chuyển `runner`, khiến node tiếp theo chưa được kiểm tra.

Ví dụ:

```text
A -> A -> A -> None
```

Kết quả đúng: `A -> None`, bỏ 2 bài.

Kết quả AI: `A -> A -> None`, chỉ bỏ 1 bài.

Cách sửa: Chỉ di chuyển `runner` khi không xóa node.

**Lỗi 2: Không cập nhật tail**

Khi xóa node cuối, `tail` vẫn trỏ đến node đã bị xóa.

Ví dụ:

```text
A -> B -> B -> None
```

Sau khi xóa, `tail` phải trỏ đến B còn lại.

Cách sửa:

```python
if duplicate == playlist.tail:
    playlist.tail = runner
```

**Lỗi 3: Không cập nhật size**

Hàm AI chỉ tăng biến `removed` mà không giảm `playlist.size`.

Cách sửa:

```python
playlist.size -= 1
```

---

### 2. Bảng kiểm chứng mã AI ban đầu

Quy ước: A = ZM001, B = ZM002, C = ZM003.

| STT | Dữ liệu | Kết quả đúng | Kết quả AI |
|---|---|---|---|
| 1 | `[]` | Rỗng, size 0, tail None | Đúng |
| 2 | `[A]` | A, size 1, tail A | Đúng |
| 3 | `[A,A]` | A, bỏ 1 | Sai size, tail |
| 4 | `[A,A,A]` | A, bỏ 2 | Còn bài trùng |
| 5 | `[A,B,A]` | A → B, bỏ 1 | Sai size, tail |
| 6 | `[A,B,C,C]` | A → B → C, bỏ 1 | Sai size, tail |

### 3. Nguyên nhân và cách khắc phục

- Bài trùng liền kề: Không di chuyển `runner` sau khi xóa.
- Xóa node cuối: Cập nhật `tail` về node đứng trước.
- Xóa node: Giảm `size` đi 1.
- Danh sách rỗng: Đảm bảo `head` và `tail` đều bằng `None`.
- Sau khi lọc: Đảm bảo `tail.next = None`.

### 4. Nhật ký giữ – sửa – loại bỏ

| Thành phần | Quyết định | Lý do |
|---|---|---|
| Biến `removed` | Giữ | Đếm số bài đã xóa |
| Biến `current` | Giữ | Duyệt node |
| Biến `runner` | Giữ | Kiểm tra node phía sau |
| Hai vòng lặp | Giữ | Không cần bộ nhớ phụ |
| Lệnh di chuyển `runner` | Sửa | Tránh bỏ sót bài trùng |
| Cập nhật `tail` | Bổ sung | Đảm bảo node cuối chính xác |
| Cập nhật `size` | Bổ sung | Đảm bảo số bài chính xác |
| Sử dụng `set` | Bổ sung | Tăng tốc độ lọc bài trùng |

### 5. Giải pháp thứ hai: Sử dụng set

Sử dụng `set` để ghi nhớ các mã bài đã xuất hiện.

Các bước:
1. Tạo tập hợp `seen` rỗng.
2. Duyệt danh sách từ `head`.
3. Nếu mã chưa có trong `seen`, thêm mã vào tập hợp và giữ node.
4. Nếu mã đã tồn tại, xóa node hiện tại.
5. Cập nhật `tail`, `size` và liên kết.
6. Trả về số bài đã xóa.

### 6. So sánh hai giải pháp

| Tiêu chí | Hai vòng lặp | Dùng set |
|---|---|---|
| Thời gian | O(n²) | O(n) trung bình |
| Bộ nhớ thêm | O(1) | O(n) |
| Số lượt duyệt | Nhiều lượt | Một lượt |
| Độ dễ đọc | Dễ hiểu | Khá dễ hiểu |
| 100 bài | Chấp nhận được | Nhanh |
| 10.000 bài | Có thể chậm | Phù hợp |

Với 10.000 bài, hai vòng lặp có thể thực hiện khoảng:

\[
\frac{10000 \times 9999}{2}
=49.995.000
\]

Tương đương gần 50 triệu lượt so sánh trong trường hợp tất cả mã đều khác nhau.

### 7. Nhận xét lời giải thích của AI

AI giải thích đúng về độ phức tạp O(n²) và bộ nhớ phụ O(1) của giải pháp ban đầu.

Tuy nhiên, ba test có sẵn chưa đủ để phát hiện lỗi. Hàm chưa xử lý đúng bài trùng liền kề, chưa cập nhật `tail` và `size`.

Vì vậy, không nên đưa mã AI ban đầu lên bản chính thức khi chưa kiểm thử đầy đủ.

### 8. Kết luận

Sau khi kiểm duyệt, đã xác định và sửa được ba lỗi trong mã AI.

Cả hai giải pháp đều có thể lọc bài trùng và giữ lại lần xuất hiện đầu tiên.

- `remove_duplicates()`: Phù hợp học tập, không sử dụng bộ nhớ phụ.
- `remove_duplicates_fast()`: Phù hợp danh sách dài nhờ sử dụng `set`, có thời gian trung bình O(n).

**Lựa chọn:** Sử dụng `remove_duplicates_fast()` cho bản chính thức vì tốc độ xử lý tốt hơn khi danh sách có nhiều bài.

Sau khi sửa, cần kiểm tra `size`, `tail`, `tail.next` và thao tác thêm bài mới để đảm bảo danh sách liên kết luôn chính xác.