from doanh_so import (
    add_sales,
    average_sales,
    best_and_worst,
    count_kpi,
    get_ranked_staff,
    make_staff,
    remove_staff,
)


def parse_positive_int(raw_text):
    """Chuyển chuỗi thành số nguyên dương. Trả về None nếu không hợp lệ."""
    text = raw_text.strip()
    if not text.isdigit():
        return None
    val = int(text)
    return val if val > 0 else None


def print_staff_list(staff_list):
    """In danh sách nhân viên theo định dạng chuẩn."""
    for idx, emp in enumerate(staff_list, start=1):
        print(f"{idx}. {emp[0]} | {emp[1]} | {emp[2]} triệu")


def main():
    staff = make_staff()

    while True:
        print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            if not staff:
                print("Chưa có nhân viên nào.")
                continue
            print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
            sub = input("Chọn cách xem: ").strip()
            if sub == "1":
                print_staff_list(staff)
            elif sub == "2":
                print_staff_list(get_ranked_staff(staff))
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
            sub = input("Chọn cập nhật: ").strip()
            if sub == "1":
                staff_id = input("Mã nhân viên: ").strip()
                raw_amount = input("Doanh số đơn mới (triệu): ")
                amount = parse_positive_int(raw_amount)
                if amount is None:
                    print("Doanh số phải là số nguyên dương.")
                    continue
                ok, msg = add_sales(staff, staff_id, amount)
                if not ok:
                    print(msg)
            elif sub == "2":
                staff_id = input("Mã nhân viên: ").strip()
                ok, msg = remove_staff(staff, staff_id)
                if not ok:
                    print(msg)
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "3":
            if not staff:
                print("Chưa có nhân viên nào.")
                continue
            best_emp, worst_emp = best_and_worst(staff)
            print(f"Cao nhất: {best_emp[0]} | {best_emp[1]} | {best_emp[2]} triệu")
            print(f"Thấp nhất: {worst_emp[0]} | {worst_emp[1]} | {worst_emp[2]} triệu")

        elif choice == "4":
            if not staff:
                print("Chưa có nhân viên nào.")
                continue
            print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
            sub = input("Chọn thống kê: ").strip()
            if sub == "1":
                raw_kpi = input("Ngưỡng KPI (triệu): ")
                kpi = parse_positive_int(raw_kpi)
                if kpi is None:
                    print("Ngưỡng KPI phải là số nguyên dương.")
                    continue
                passed = count_kpi(staff, kpi)
                print(f"Đạt KPI {kpi} triệu: {passed}/{len(staff)} nhân viên.")
            elif sub == "2":
                avg = average_sales(staff)
                avg_str = f"{avg:.1f}".replace(".", ",")
                print(f"Doanh số trung bình: {avg_str} triệu.")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
