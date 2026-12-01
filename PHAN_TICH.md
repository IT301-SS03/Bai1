# PHÂN TÍCH VÀ THIẾT KẾ - TGDĐ SALES BOARD CLI

## 1. Phân tích Input / Output và Xử lý Bẫy (Edge Cases)

Cấu trúc dữ liệu trung tâm: Danh sách `staff` chứa các danh sách con `[ma_nv: str, ho_ten: str, doanh_so: int]`.

### Chức năng 1: Xem bảng doanh số
* **Input:** Lựa chọn menu phụ (`1` hoặc `2`).
* **Output (Bình thường):**
  * Chọn `1`: In danh sách nhân viên theo thứ tự hiện tại trong mảng gốc: `<STT>. <Mã> | <Tên> | <Doanh số> triệu`.
  * Chọn `2`: In danh sách sắp xếp giảm dần theo doanh số.
* **Xử lý bẫy:**
  * *Bảng rỗng (Bẫy 3):* Kiểm tra trước khi hỏi menu phụ. In `Chưa có nhân viên nào.`.
  * *Doanh số bằng nhau (Bẫy 1):* Sử dụng thuật toán sắp xếp ổn định (Timsort của Python) theo khóa doanh số giảm dần để giữ nguyên thứ tự tương đối ban đầu (VD: NV02 đứng trước NV04).
  * *Menu phụ sai (Bẫy 4):* Nhập khác `1`, `2` -> In `Lựa chọn không hợp lệ.`.

### Chức năng 2: Cập nhật nhân viên
* **Input:** Lựa chọn menu phụ (`1` hoặc `2`), `ma_nv` (chuỗi), và `doanh_so_them` (nếu chọn `1`).
* **Output (Bình thường):**
  * Chọn `1`: Tìm nhân viên theo mã, cộng dồn doanh số mới vào doanh số hiện tại, cập nhật trực tiếp trên danh sách gốc.
  * Chọn `2`: Tìm nhân viên theo mã và xóa khỏi danh sách gốc.
* **Xử lý bẫy:**
  * *Mã không tồn tại (Bẫy 2):* In `Không có nhân viên <MÃ>.` (chuyển mã nhập vào thành chữ in hoa `.strip().upper()` để đối chiếu chuẩn xác), bảng giữ nguyên.
  * *Doanh số nhập sai (Bẫy 2):* Không phải số nguyên hoặc <= 0 -> In thông báo lỗi theo quy định docstring, bảng giữ nguyên.
  * *Menu phụ sai (Bẫy 4):* In `Lựa chọn không hợp lệ.`.

### Chức năng 3: Cao nhất và thấp nhất
* **Input:** Không có (dữ liệu lấy từ bảng `staff`).
* **Output (Bình thường):**
  * Dòng 1: `Cao nhất: <Mã> | <Tên> | <Doanh số> triệu`
  * Dòng 2: `Thấp nhất: <Mã> | <Tên> | <Doanh số> triệu`
* **Xử lý bẫy:**
  * *Bảng rỗng (Bẫy 3):* In `Chưa có nhân viên nào.`.
  * *Doanh số bằng nhau (Bẫy 1):* Dùng so sánh ngặt (`>` cho cao nhất và `<` cho thấp nhất) khi duyệt từ trái sang phải để luôn giữ lại người xuất hiện đầu tiên.

### Chức năng 4: Thống kê
* **Input:** Lựa chọn menu phụ (`1` hoặc `2`), `nguong_kpi` (nếu chọn `1`).
* **Output (Bình thường):**
  * Chọn `1`: In `Đạt KPI <ngưỡng> triệu: <số_đạt>/<tổng_số> nhân viên.`
  * Chọn `2`: In doanh số trung bình định dạng 1 chữ số thập phân, thay dấu chấm bằng dấu phẩy (VD: `Doanh số trung bình: 104,0 triệu.`).
* **Xử lý bẫy:**
  * *Bảng rỗng (Bẫy 3):* In `Chưa có nhân viên nào.`, tuyệt đối không thực hiện phép chia `tong_doanh_so / len(staff)` để tránh lỗi `ZeroDivisionError`.
  * *Ngưỡng KPI nhập sai (Bẫy 2):* Không phải số nguyên hoặc <= 0 -> In thông báo lỗi theo docstring.
  * *Menu phụ sai (Bẫy 4):* In `Lựa chọn không hợp lệ.`.

### Chức năng 5 & Menu chính
* **Menu chính sai (Bẫy 4):** Nhập khác `1..5` -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.
* **Chức năng 5:** In `Đã chốt bảng doanh số. Tạm biệt!` và kết thúc vòng lặp.

---

## 2. Luồng chương trình (Mã giả `main.py`)

```text
KHỞI TẠO staff = make_staff()
LẶP VÔ HẠN:
    In menu chính (1-5)
    Đọc choice từ bàn phím
    NẾU choice == "1":
        NẾU staff rỗng: In "Chưa có nhân viên nào."; TIẾP TỤC
        Hỏi menu phụ (1: Thứ tự bảng, 2: Xếp hạng)
        Xử lý in bảng hoặc báo lỗi menu phụ
    NẾU choice == "2":
        Hỏi menu phụ (1: Cộng doanh số, 2: Xóa nhân viên)
        Kiểm tra hợp lệ mã NV & số nguyên dương -> Gọi hàm cập nhật
    NẾU choice == "3":
        NẾU staff rỗng: In "Chưa có nhân viên nào."; TIẾP TỤC
        Gọi best_and_worst(staff) -> In kết quả Cao nhất / Thấp nhất
    NẾU choice == "4":
        NẾU staff rỗng: In "Chưa có nhân viên nào."; TIẾP TỤC
        Hỏi menu phụ (1: Đạt KPI, 2: Trung bình)
        Xử lý thống kê hoặc báo lỗi
    NẾU choice == "5":
        In "Đã chốt bảng doanh số. Tạm biệt!"
        THOÁT VÒNG LẶP
    NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

---

## 3. So sánh kỹ thuật

### A. Xếp hạng: `list.sort()` vs `sorted()`
| Tiêu chí | `list.sort()` | `sorted()` |
| :--- | :--- | :--- |
| **Tác động lên bảng gốc** | Sắp xếp tại chỗ (in-place), **làm thay đổi** thứ tự bảng gốc. | Tạo ra một danh sách mới, **giữ nguyên** bảng gốc. |
| **Bộ nhớ phụ** | O(1) (hoặc O(n) tạm thời cho Timsort). | O(n) do phải cấp phát danh sách bản sao. |
| **Giá trị trả về** | `None` | Trả về `list` đã sắp xếp. |

* **Lựa chọn:** Sử dụng **`sorted(staff, key=lambda x: x[2], reverse=True)`**.
* **Lý do:**
  1. Đề bài yêu cầu bảng gốc dùng để chấm công nên **không được thay đổi thứ tự** khi xem xếp hạng.
  2. Python dùng thuật toán **Timsort** có tính ổn định (*stable sort*), nên khi dùng `reverse=True` theo doanh số `x[2]`, các nhân viên có doanh số bằng nhau vẫn giữ nguyên thứ tự trước/sau như trong bảng gốc.

### B. Tìm Cao nhất & Thấp nhất: Duyệt 1 lượt vs Sắp xếp
| Tiêu chí | Duyệt 1 lượt (`best_and_worst`) | Sắp xếp rồi lấy đầu/cuối |
| :--- | :--- | :--- |
| **Độ phức tạp thời gian** | **O(n)** — Chỉ duyệt đúng n-1 lần so sánh. | **O(n log n)** — Tốn chi phí sắp xếp toàn bộ mảng. |
| **Bộ nhớ phụ** | **O(1)** — Chỉ lưu 2 biến tham chiếu `best` và `worst`. | **O(n)** — Phải tạo bản sao mảng để không hỏng bảng gốc. |

* **Kết luận:** Với quy mô hàng trăm nghìn nhân viên (n >= 10^5), duyệt một lượt O(n) nhanh hơn gấp nhiều lần, tiết kiệm RAM tối đa và dễ dàng kiểm soát quy tắc "bằng nhau lấy người đứng trước" bằng toán tử `>` và `<`.
