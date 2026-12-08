import subprocess
import sys
import time
from pathlib import Path
from lo_trinh import *


def test_insert():
    r = make_route()
    assert insert_stop(r, 2, 'Vincom Đồng Khởi') == 4
    assert r[1] == 'Vincom Đồng Khởi'
    assert insert_stop(r, len(r)+1, 'Cuối') == 0
    assert insert_stop(r, 1, 'Đầu') == 7
    assert r[0] == 'Đầu' and r[-1] == 'Cuối'


def test_remove():
    r = ['A','B','C']
    assert remove_stop(r, 1) == ('A',2) and r == ['B','C']
    assert remove_stop(r, 2) == ('C',0) and r == ['B']
    assert remove_stop(r, 1) == ('B',0) and not r


def test_reverse():
    r = [1,2,3,4,5]
    assert reverse_range(r,1,3) == 1 and r == [1,4,3,2,5]
    assert reverse_route(r) == 2 and r == [5,2,3,4,1]
    assert reverse_route([]) == reverse_route([1]) == 0


def test_rotate():
    for n in range(1, 20):
        for k in range(1,n+1):
            r = list(range(n)); original = r.copy(); identity = id(r)
            count = rotate_route(r,k)
            assert r == original[k-1:] + original[:k-1] and id(r)==identity
            assert count == (0 if k==1 else (k-1)//2+(n-k+1)//2+n//2)
    assert rotate_route([],1)==0
    for fn,args in [(insert_stop,([],2,'A')), (insert_stop,([],1,' ')), (remove_stop,([],1)), (rotate_route,(['A'],2))]:
        try: fn(*args)
        except ValueError: continue
        raise AssertionError('Thiếu kiểm tra dữ liệu sai')


def test_performance():
    r = list(range(200000)); start = time.perf_counter()
    rotate_route(r,100001); elapsed = time.perf_counter()-start
    assert elapsed < 2 and r[0]==100000 and r[-1]==99999
    print(f'200.000 điểm: {elapsed:.6f} giây')


def test_cli():
    data = '\n'.join(['1','2','2','Vincom Đồng Khởi','2','9','X','2','abc','X','2','1',' ','3','2','4','1','4','2','3','4','9','9','5'])+'\n'
    result = subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))],input=data,text=True,encoding='utf-8',capture_output=True,timeout=5)
    assert result.returncode==0, result.stderr
    for expected in ['1. Kho Quận 1 -> 2. Chợ Bến Thành','Đã chèn vào vị trí 2 (dịch 4 điểm).','Lỗi: Vị trí phải từ 1 đến 7','Lỗi: Vị trí phải là số nguyên','Lỗi: Tên điểm dừng không được để trống','Đã xóa Vincom Đồng Khởi (dịch 4 điểm).','Đã đảo ngược lộ trình (đổi chỗ 2 lần).','Đã xoay lộ trình từ điểm thứ 3 (đổi chỗ 4 lần).','Lỗi: Thao tác không hợp lệ','Lỗi: Chức năng không hợp lệ','Tạm biệt!']:
        assert expected in result.stdout, expected


if __name__ == '__main__':
    for test in [test_insert,test_remove,test_reverse,test_rotate,test_performance,test_cli]:
        test(); print('PASS:',test.__name__)
    print('6/6 mục đạt')
