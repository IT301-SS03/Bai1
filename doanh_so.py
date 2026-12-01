import copy

# Dữ liệu mẫu có sẵn
SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Trả về bản sao độc lập của danh sách 5 nhân viên mẫu."""
    return copy.deepcopy(SAMPLE_STAFF)


def get_ranked_staff(staff):
    """
    Trả về danh sách nhân viên sắp xếp giảm dần theo doanh số.
    Giữ nguyên bảng gốc và giữ thứ tự ban đầu nếu doanh số bằng nhau.
    """
    return sorted(staff, key=lambda item: item[2], reverse=True)


def find_staff_index(staff, staff_id):
    """Tìm chỉ số của nhân viên theo mã. Trả về -1 nếu không tìm thấy."""
    target_id = staff_id.strip().upper()
    for idx, emp in enumerate(staff):
        if emp[0].upper() == target_id:
            return idx
    return -1


def add_sales(staff, staff_id, amount):
    """
    Cộng thêm doanh số cho nhân viên theo mã.
    Trả về (True, "") nếu thành công, hoặc (False, thông_báo_lỗi) nếu thất bại.
    """
    idx = find_staff_index(staff, staff_id)
    if idx == -1:
        return False, f"Không có nhân viên {staff_id.strip().upper()}."

    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
        return False, "Doanh số phải là số nguyên dương."

    staff[idx][2] += amount
    return True, ""


def remove_staff(staff, staff_id):
    """
    Xóa nhân viên khỏi danh sách theo mã.
    Trả về (True, "") nếu thành công, hoặc (False, thông_báo_lỗi) nếu không có mã.
    """
    idx = find_staff_index(staff, staff_id)
    if idx == -1:
        return False, f"Không có nhân viên {staff_id.strip().upper()}."

    staff.pop(idx)
    return True, ""


def best_and_worst(staff):
    """
    Tìm đồng thời nhân viên có doanh số cao nhất và thấp nhất trong 1 vòng lặp.
    Không dùng sort, sorted, max, min. Bằng nhau lấy người đứng trước.
    Trả về (best_emp, worst_emp) hoặc (None, None) nếu danh sách rỗng.
    """
    if not staff:
        return None, None

    best_emp = staff[0]
    worst_emp = staff[0]

    for i in range(1, len(staff)):
        current = staff[i]
        # Dùng dấu > và < ngặt để giữ người đứng trước khi bằng nhau
        if current[2] > best_emp[2]:
            best_emp = current
        if current[2] < worst_emp[2]:
            worst_emp = current

    return best_emp, worst_emp


def count_kpi(staff, kpi_threshold):
    """Đếm số nhân viên có doanh số >= ngưỡng KPI."""
    count = 0
    for emp in staff:
        if emp[2] >= kpi_threshold:
            count += 1
    return count


def average_sales(staff):
    """Tính doanh số trung bình. Trả về 0.0 nếu danh sách rỗng."""
    if not staff:
        return 0.0
    total = 0
    for emp in staff:
        total += emp[2]
    return total / len(staff)
