"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            text = input("Chọn chức năng (0-10): ")
        except EOFError:
            break
        s = text.strip()
        if s.isascii() and s.isdigit() and int(s) <= 10:
            chon = int(s)
        else:
            chon = None
        try:
            if chon is None:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            elif chon == 0:
                print("Tạm biệt!")
                print()
                break
            elif chon == 1:
                bs = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bs, pin)
                print("Đã xếp " + bs + (" vào hàng ưu tiên." if loai == "uu_tien" else " vào hàng thường."))
            elif chon == 2:
                bs = tram.goi_xe()
                print("Mời xe " + bs + " vào trụ sạc." if bs is not None else "Không có xe đang chờ.")
            elif chon == 3:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if tram.roi_hang(bs):
                    print("Xe " + bs + " đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            elif chon == 4:
                uu, thuong = tram.so_xe_cho()
                print("Ưu tiên (" + str(uu) + "): " + noi(tram.uu_tien.to_list()))
                print("Thường (" + str(thuong) + "): " + noi(tram.thuong.to_list()))
                print("Vừa gọi: " + noi(list(tram.gan_day)))
            elif chon == 5:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print("Đã đặt lịch cho " + bs + ".")
                print("Lịch sạc: " + noi(lich.ds_lich))
            elif chon == 6:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bs):
                    print("Đã huỷ lịch của " + bs + ".")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print("Lịch sạc: " + noi(lich.ds_lich))
            elif chon == 7:
                bs = lich.hoan_tac()
                print("Đã hoàn tác thao tác của " + bs + "." if bs is not None else "Không có thao tác để hoàn tác.")
                print("Lịch sạc: " + noi(lich.ds_lich))
            elif chon == 8:
                bs = lich.lam_lai()
                print("Đã làm lại thao tác của " + bs + "." if bs is not None else "Không có thao tác để làm lại.")
                print("Lịch sạc: " + noi(lich.ds_lich))
            elif chon == 9:
                text = input("Số kWh: ").strip()
                if text == "" or not text.isascii() or not text.isdigit():
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                kwh = int(text)
                if kwh < 1 or kwh > 200:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                print("Tiền sạc " + str(kwh) + " kWh: " + dinh_dang_tien(tien_sac(kwh)))
            else:
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, a, b, c in do_goi_het([20000, 40000, 80000]):
                    print(str(n) + " | " + str(a) + " | " + str(b) + " | " + str(c))
        except (ValueError, IndexError) as loi:
            print("Lỗi: " + str(loi))
        print()


if __name__ == "__main__":
    main()
