"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một trạm sạc."""
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20             # pin dưới mức này (%) vào hàng ưu tiên
TOI_DA_UU_TIEN_LIEN_TIEP = 3    # sau 3 xe ưu tiên liên tiếp phải gọi 1 xe thường (nếu có)
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ số, 1 chữ cái, dấu -,
    3 chữ số, dấu ., 2 chữ số (ví dụ 51K-123.45). Sai báo ValueError("Biển số không hợp lệ")."""
    if not isinstance(text, str):
        raise ValueError("Biển số không hợp lệ")
    bs = text.strip().upper()
    ok = (len(bs) == 10 and bs[:2].isascii() and bs[:2].isdigit()
          and bs[2].isalpha() and bs[2].isascii() and bs[3] == "-"
          and bs[4:7].isascii() and bs[4:7].isdigit()
          and bs[7] == "." and bs[8:].isascii() and bs[8:].isdigit())
    if not ok:
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.uu_tien = self.hang_uu_tien
        self.thuong = self.hang_thuong
        self._lien_tiep = 0                          # số xe ưu tiên vừa gọi liên tiếp
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)   # các xe vừa gọi, mới nhất ở cuối

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if isinstance(pin_text, bool):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        s = str(pin_text).strip()
        if s == "" or not s.isascii() or not s.isdigit():
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        pin = int(s)
        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if bien_so in self.hang_uu_tien.to_list() or bien_so in self.hang_thuong.to_list():
            raise ValueError("Xe đã có trong hàng chờ")
        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        if not self.hang_uu_tien.is_empty() and (
            self._lien_tiep < TOI_DA_UU_TIEN_LIEN_TIEP
            or self.hang_thuong.is_empty()
        ):
            bien_so = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1
        elif not self.hang_thuong.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0
        else:
            return None
        self.gan_day.append(bien_so)
        return bien_so

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)

    def so_xe_cho(self):
        return (self.hang_uu_tien.size(), self.hang_thuong.size())
