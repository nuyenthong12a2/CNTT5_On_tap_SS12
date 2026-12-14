from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import chuan_hoa_bien_so
from ai_thong_ke import bo_phien_xong


def test_queue_rong_dequeue_bao_loi():
    hang = LinkedQueue()
    try:
        hang.dequeue()
        assert False
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"


def test_queue_roi_hang_dau():
    hang = LinkedQueue()
    for x in ["A", "B", "C"]:
        hang.enqueue(x)
    assert hang.roi_hang("A") is True
    assert hang.to_list() == ["B", "C"]


def test_queue_roi_hang_giua():
    hang = LinkedQueue()
    for x in ["A", "B", "C"]:
        hang.enqueue(x)
    assert hang.roi_hang("B") is True
    assert hang.to_list() == ["A", "C"]


def test_queue_roi_hang_cuoi_duy_nhat():
    hang = LinkedQueue()
    hang.enqueue("A")
    hang.enqueue("B")
    assert hang.roi_hang("B") is True
    assert hang.tail is hang.head
    assert hang.roi_hang("A") is True
    assert hang.head is None and hang.tail is None


def test_stack_rong():
    ngan = LinkedStack()
    try:
        ngan.pop()
        assert False
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"
    try:
        ngan.peek()
        assert False
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"


def test_lich_huy_hoan_tac():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.huy_lich("51K-111.11") is True
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]


def test_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.hoan_tac()
    lich.dat_lich("51K-222.22")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-222.22"]


def test_bien_so_chi_nhan_chu_so_ascii():
    assert chuan_hoa_bien_so(" 51k-123.45 ") == "51K-123.45"
    for bien_so in ("٥١K-١٢٣.٤٥", "５１K-１２３.４５", None):
        try:
            chuan_hoa_bien_so(bien_so)
            assert False, "Biển số không hợp lệ phải bị từ chối"
        except ValueError as loi:
            assert str(loi) == "Biển số không hợp lệ"


def test_bo_phien_xong_giu_du_lieu_goc_va_loc_du_cac_phien_lien_tiep():
    ds = [
        {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
        {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"},
        {"bien_so": "51K-333.33", "kwh": 30, "trang_thai": "dang_sac"},
    ]

    ket_qua = bo_phien_xong(ds)

    assert [phien["bien_so"] for phien in ket_qua] == ["51K-333.33"]
    assert len(ds) == 3
