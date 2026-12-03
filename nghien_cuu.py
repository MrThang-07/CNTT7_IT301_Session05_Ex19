"""So sánh bộ nhớ và tốc độ đọc của list lồng nhau và list phẳng."""
import platform
import sys
import timeit

ROWS = 200
COLS = 50
REPEATS = 1_000_000
ROW = 123
COL = 34

nested = [[None for _ in range(COLS)] for _ in range(ROWS)]
flat = [None for _ in range(ROWS * COLS)]

# getsizeof() chỉ tính trực tiếp object; cộng thêm từng hàng để có tổng list lồng.
nested_bytes = sys.getsizeof(nested) + sum(sys.getsizeof(row) for row in nested)
flat_bytes = sys.getsizeof(flat)

nested_read = timeit.timeit(lambda: nested[ROW][COL], number=REPEATS)
flat_read = timeit.timeit(lambda: flat[ROW * COLS + COL], number=REPEATS)

print("Python:", sys.version.split()[0], "|", platform.platform())
print(f"Kích thước: {ROWS} x {COLS}; số lần đọc: {REPEATS:,}")
print(f"List lồng nhau: {nested_bytes:,} byte")
print(f"List phẳng:     {flat_bytes:,} byte")
print(f"Đọc list lồng:  {nested_read:.6f} giây")
print(f"Đọc list phẳng: {flat_read:.6f} giây")
