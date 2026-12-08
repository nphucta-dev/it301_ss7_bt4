def make_route():
    return ['Kho Quận 1', 'Chợ Bến Thành', 'Nhà thờ Đức Bà', 'Landmark 81', 'Thảo Điền']


def check_name(name):
    return isinstance(name, str) and bool(name.strip())


def check_position(position, maximum):
    if type(position) is not int or not 1 <= position <= maximum:
        raise ValueError(f'Vị trí phải từ 1 đến {maximum}')


def insert_stop(route, position, name):
    n = len(route)
    check_position(position, n + 1)
    if not check_name(name):
        raise ValueError('Tên điểm dừng không được để trống')
    route.append(None)
    # Dịch từ phải sang trái để không ghi đè dữ liệu chưa đọc.
    for i in range(n, position - 1, -1):
        route[i] = route[i - 1]
    route[position - 1] = name.strip()
    return n - position + 1


def remove_stop(route, position):
    n = len(route)
    if not n:
        raise ValueError('Lộ trình rỗng')
    check_position(position, n)
    name = route[position - 1]
    for i in range(position - 1, n - 1):
        route[i] = route[i + 1]
    del route[-1]
    return name, n - position


def reverse_range(route, left, right):
    """Đảo đoạn chỉ số 0-based, bao gồm hai đầu; đoạn rỗng hợp lệ."""
    count = 0
    while left < right:
        route[left], route[right] = route[right], route[left]
        left += 1
        right -= 1
        count += 1
    return count


def reverse_route(route):
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """k là vị trí 1-based. Đảo A, đảo B, rồi đảo toàn bộ để AB thành BA."""
    n = len(route)
    if not n:
        if k == 1:
            return 0
        raise ValueError('Lộ trình rỗng')
    check_position(k, n)
    if k == 1:
        return 0
    return (reverse_range(route, 0, k - 2)
            + reverse_range(route, k - 1, n - 1)
            + reverse_range(route, 0, n - 1))
