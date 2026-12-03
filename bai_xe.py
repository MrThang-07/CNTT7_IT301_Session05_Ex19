"""Bãi đỗ xe điện GrabBike nhiều hàng, nhiều cột tại trạm sạc."""


def make_lot(rows, cols):
    """Tạo bãi rows x cols; mỗi hàng là một list độc lập."""
    if type(rows) is not int or type(cols) is not int or rows <= 0 or cols <= 0:
        raise ValueError("Kích thước bãi không hợp lệ")
    return [[None for _ in range(cols)] for _ in range(rows)]


def find(lot, code):
    """Trả về (hàng, cột) của xe; không tìm thấy trả None."""
    for r, row in enumerate(lot):
        for c, value in enumerate(row):
            if value == code:
                return (r, c)
    return None


def park(lot, code):
    """Đỗ vào ô trống đầu tiên; xe trùng hoặc bãi đầy trả None."""
    first_empty = None
    duplicated = False
    # Một lượt duyệt: vừa kiểm tra mã xe, vừa ghi nhớ ô trống đầu tiên.
    for r, row in enumerate(lot):
        for c, value in enumerate(row):
            if value == code:
                duplicated = True
            if value is None and first_empty is None:
                first_empty = (r, c)
    if duplicated or first_empty is None:
        return None
    r, c = first_empty
    lot[r][c] = code
    return first_empty


def leave(lot, code):
    """Cho xe rời bãi; trả True nếu tìm thấy xe."""
    spot = find(lot, code)
    if spot is None:
        return False
    r, c = spot
    lot[r][c] = None
    return True


def slot_number(lot, row, col):
    """Đổi chỉ số (row, col) thành số ô bắt đầu từ 1."""
    if (type(row) is not int or type(col) is not int
            or row < 0 or row >= len(lot)
            or col < 0 or col >= len(lot[row])):
        raise IndexError("Ô ngoài bãi")
    cols = len(lot[row])
    return row * cols + col + 1


def occupancy(lot):
    """Trả về số xe ở từng hàng, không tạo list gộp toàn bãi."""
    return [sum(value is not None for value in row) for row in lot]


if __name__ == "__main__":
    lot = make_lot(2, 3)
    for code in ("XE01", "XE02", "XE03", "XE04"):
        spot = park(lot, code)
        print(f"{code} đỗ tại {spot}, ô số {slot_number(lot, *spot)}")
    print("Đỗ lại XE02:", park(lot, "XE02"))
    print("XE02 rời bãi:", leave(lot, "XE02"), "| XE09 rời bãi:", leave(lot, "XE09"))
    print("XE05 đỗ tại:", park(lot, "XE05"), "| số xe mỗi hàng:", occupancy(lot))
    print("XE06, XE07 đỗ tại:", park(lot, "XE06"), park(lot, "XE07"), "| bãi:", lot)
