# Phân tích và thiết kế: bãi đỗ xe điện

## 1. Input / Output

Quy ước: `R` là số hàng, `C` là số cột. Mỗi ô chứa mã xe (chuỗi) hoặc `None`.

| Hàm | Đầu vào | Kết quả khi hợp lệ | Trường hợp biên / bẫy |
|---|---|---|---|
| `make_lot(rows, cols)` | Hai số nguyên dương | Ma trận `R x C`, mọi ô là `None` | Nếu một kích thước không phải `int` thực sự hoặc không dương (kể cả `2.0`, chuỗi, `True`) thì ném `ValueError("Kích thước bãi không hợp lệ")`. Mỗi hàng là một list riêng. |
| `find(lot, code)` | Bãi và mã xe | `(row, col)` nếu tìm thấy | Không có xe trả `None`; không thay đổi bãi. |
| `park(lot, code)` | Bãi và mã xe mới | Vị trí ô trống đầu tiên theo thứ tự hàng rồi cột | Mã đã có hoặc bãi đầy trả `None`, không thay đổi bãi. Ô trống giữa bãi được ưu tiên trước các ô trống phía sau. |
| `leave(lot, code)` | Bãi và mã xe | `True` nếu xe có mặt và được xóa | Không tìm thấy trả `False`; các ô khác giữ nguyên. |
| `slot_number(lot, row, col)` | Bãi, chỉ số hàng và cột (đếm từ 0) | Số ô bắt đầu từ 1 | Chỉ số không phải số nguyên hoặc nằm ngoài bãi ném `IndexError("Ô ngoài bãi")`. |
| `occupancy(lot)` | Bãi | List gồm số xe của từng hàng | Hàng trống có kết quả `0`; không làm thay đổi bãi và không tạo list gộp tất cả ô. |

## 2. Sơ đồ tham chiếu; kiểm chứng bằng `is`

### Cách tạo sai: `[[None] * 3] * 2`

```text
lot ──> list ngoài
        ├── [0] ──┐
        └── [1] ──┴──> cùng một list hàng
                       [None, None, None]
```

Hai phần tử của list ngoài cùng trỏ đến **một đối tượng list hàng**. Vì vậy `lot[0] is lot[1]` cho kết quả `True`. Gán `lot[0][1] = "XE01"` sẽ làm `lot[1][1]` cũng thành `"XE01"`.

### Cách tạo đúng trong `make_lot`

```python
lot = [[None for _ in range(cols)] for _ in range(rows)]
```

```text
lot ──> list ngoài
        ├── [0] ──> list hàng 0: [None, None, None]
        └── [1] ──> list hàng 1: [None, None, None]
```

Mỗi lần lặp tạo một list hàng mới, nên `lot[0] is lot[1]` cho kết quả `False`. Có thể tự kiểm chứng:

```python
bad = [[None] * 3] * 2
good = [[None for _ in range(3)] for _ in range(2)]
print(bad[0] is bad[1])    # True
print(good[0] is good[1])  # False
```

## 3. Công thức số ô và công thức ngược

Với bãi có `C` cột, chỉ số bắt đầu từ 0:

- Từ `(row, col)` sang số ô (bắt đầu từ 1):

  `slot = row * C + col + 1`

- Từ số ô `slot` sang chỉ số (bắt đầu từ 0):

  `row, col = divmod(slot - 1, C)`

Kiểm tra bãi `3 x 4`:

| Vị trí (row, col) | Phép tính | Số ô |
|---|---:|---:|
| `(0, 0)` | `0 * 4 + 0 + 1` | 1 |
| `(1, 0)` | `1 * 4 + 0 + 1` | 5 |
| `(2, 3)` | `2 * 4 + 3 + 1` | 12 |

Chiều ngược: `slot = 5` thì `divmod(5 - 1, 4) = (1, 0)`; `slot = 12` thì `divmod(12 - 1, 4) = (2, 3)`.

## 4. Số ô phải xét trong `park`; duyệt một lần

Nếu viết thành hai lượt độc lập:

1. Kiểm tra mã xe đã tồn tại: trường hợp xấu nhất phải xét `R * C` ô (xe không có hoặc nằm ở ô cuối).
2. Tìm ô trống đầu tiên: trường hợp xấu nhất cũng phải xét `R * C` ô (bãi đầy hoặc ô trống đầu tiên ở cuối).

Tổng trường hợp xấu nhất có thể gần `2 * R * C` lần kiểm tra ô. Có thể chỉ duyệt **một lần** như trong `park` đã cài đặt: trong cùng vòng lặp, đánh dấu nếu gặp `code` và ghi nhớ tọa độ ô `None` đầu tiên. Sau khi duyệt hết bãi, nếu mã đã tồn tại hoặc không có ô trống thì trả `None`; nếu không, ghi mã vào ô trống đã nhớ. Cách này vẫn phải xét tối đa `R * C` ô, nhưng xử lý cả hai yêu cầu trong một lượt và không ghi xe trước khi chắc chắn mã không bị trùng.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `make_lot` | `O(R * C)` để tạo mọi ô | `O(R * C)` cho bãi được tạo |
| `find` | Xấu nhất `O(R * C)` | `O(1)` |
| `park` | `O(R * C)` (một lượt duyệt) | `O(1)` |
| `leave` | `O(R * C)` do gọi `find` | `O(1)` |
| `slot_number` | `O(1)` | `O(1)` |
| `occupancy` | `O(R * C)` | `O(R)` cho list kết quả |

Bản thân bãi chiếm `O(R * C)` tham chiếu ô, cộng chi phí của list ngoài và `R` list hàng. Dữ liệu chuỗi mã xe là các đối tượng riêng; bảng chỉ giữ tham chiếu đến chúng.

## Nghiên cứu mở rộng

### List lồng nhau và list phẳng

Với `R = 200`, `C = 50`, có tổng cộng 10.000 ô.

- **List lồng nhau**: `nested[row][col]`; cấu trúc gồm một list ngoài và 200 list hàng. Truy cập một ô cần hai lần lấy phần tử.
- **List phẳng**: `flat[row * C + col]`; chỉ có một list gồm 10.000 phần tử. Truy cập một ô cần tính chỉ số tuyến tính rồi lấy phần tử.

### Cách đo và kết quả tham khảo

Chạy `python nghien_cuu.py` để đo trên chính máy đang dùng. Chương trình sử dụng `sys.getsizeof` để cộng kích thước list ngoài với kích thước từng list hàng; với list phẳng, lấy kích thước của list duy nhất. Hai cấu trúc đều chứa `None`, nên phép đo này tập trung vào phần container, không cộng kích thước đối tượng được tham chiếu.

Kết quả lần chạy trong môi trường thực hiện bài:

| Cách lưu | Bộ nhớ (byte) | 1 triệu lần đọc (giây) |
|---|---:|---:|
| Lồng nhau | 96.056 | 0,030391 |
| Phẳng | 85.176 | 0,049004 |

Môi trường đo: Python 3.13.5, Linux x86_64. Thời gian có thể thay đổi theo máy, phiên bản Python và tải hệ thống; cần chạy lại script để có số đo của máy cá nhân. `sys.getsizeof` chỉ tính bộ nhớ trực tiếp của object, không tự tính các object mà nó tham chiếu. Vì vậy phải cộng kích thước các list hàng khi đo list lồng nhau. `timeit` phù hợp để đo các đoạn thao tác nhỏ; số đo không nên được xem là hằng số tuyệt đối.

Trong lần đo trên, list phẳng dùng ít bộ nhớ container hơn, nhưng truy cập lại chậm hơn trong phép đo đơn giản này do phải tính `row * COLS + col`. Đây là kết quả thực nghiệm của một lần chạy, không phải kết luận rằng list phẳng luôn chậm hơn trong mọi chương trình.

### Lựa chọn cho trạm sạc

Với bài toán bản đồ bãi xe, nên chọn **list lồng nhau**. Cách biểu diễn `lot[row][col]` gần với sơ đồ hàng-cột ngoài thực tế, dễ đọc, dễ kiểm tra và thuận tiện khi duyệt từng hàng để tính số xe. Kết quả đo hiện tại cũng cho thấy truy cập lồng nhau nhanh hơn trong phép thử này. List phẳng có thể phù hợp nếu cần một vùng lưu trữ liên tục hoặc giao tiếp với thư viện yêu cầu dữ liệu tuyến tính, nhưng phải tự quy đổi chỉ số và kém trực quan hơn cho người bảo trì.

### Nguồn đã đọc

1. Python Software Foundation, *The Python Standard Library — `sys.getsizeof`*: https://docs.python.org/3/library/sys.html#sys.getsizeof
2. Python Software Foundation, *`timeit` — Measure execution time of small bits of Python code*: https://docs.python.org/3/library/timeit.html
3. Python Software Foundation, *Data Structures — More on Lists*: https://docs.python.org/3/tutorial/datastructures.html
