"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    ket_qua = []
    for n in cac_n:
        ds = list(range(n))
        hang_lk = LinkedQueue()
        for i in range(n):
            hang_lk.enqueue(i)
        hang_dq = deque(range(n))

        def lay_het_list():
            for _ in range(n):
                ds.pop(0)

        def lay_het_linked():
            for _ in range(n):
                hang_lk.dequeue()

        def lay_het_deque():
            for _ in range(n):
                hang_dq.popleft()

        ms_list = timeit.timeit(lay_het_list, number=1) * 1000
        ms_linked = timeit.timeit(lay_het_linked, number=1) * 1000
        ms_deque = timeit.timeit(lay_het_deque, number=1) * 1000
        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1),
                        round(ms_deque, 1)))
    return ket_qua
