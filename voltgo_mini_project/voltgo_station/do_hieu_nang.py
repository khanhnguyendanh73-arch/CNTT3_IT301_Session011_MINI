"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def take_list(lister):
    while lister:
        lister.pop(0)


def take_linked(queue):
    while not queue.is_empty():
        queue.dequeue()


def take_deque(dq):
    while dq:
        dq.popleft()


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    # HOAN_THIEN
    ket_qua = []
    for n in cac_n:
        lister = list(range(n))
        ms_list = round(timeit.timeit(lambda: take_list(lister), number=1) * 1000, 1)

        queue = LinkedQueue()
        for i in range(n):
            queue.enqueue(i)
        ms_linked = round(timeit.timeit(lambda: take_linked(queue), number=1) * 1000, 1)

        dq = deque(range(n))
        ms_deque = round(timeit.timeit(lambda: take_deque(dq), number=1) * 1000, 1)

        ket_qua.append((n, ms_list, ms_linked, ms_deque))
    return ket_qua
