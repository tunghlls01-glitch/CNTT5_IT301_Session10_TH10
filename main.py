"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import SCREEN_SIZE, make_board, add_order, finish, bench_window

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Chỉ tạo màn hình mẫu một lần để giữ lại đơn sau mỗi lần chọn.
    board = make_board()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            match choice:
                case "1":
                    for ma, mon in board.orders:
                        print(f"{ma} | {mon}")
                    print(f"Đang hiện {len(board.orders)}/{SCREEN_SIZE} đơn")

                case "2":
                    ten_mon = input("Món: ")
                    don_moi, don_cu = add_order(board, ten_mon)
                    print(f"Đã thêm {don_moi[0]}: {don_moi[1]}.")
                    if don_cu is not None:
                        print(f"{don_cu[0]} rời màn hình.")

                case "3":
                    ma_don = input("Mã đơn: ")
                    ma, mon = finish(board, ma_don)
                    print(f"Đã xong {ma}: {mon}.")

                case "4":
                    print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
                    for n, tg_del, tg_cat, tg_deque in bench_window(SIZES):
                        print(f"{n} | {tg_del:.1f} | {tg_cat:.1f} | {tg_deque:.1f}")

                case "5":
                    print("Bếp đóng ca. Tạm biệt!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as loi:
            print(f"Lỗi: {loi}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
