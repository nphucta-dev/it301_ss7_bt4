from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def parse_position(raw):
    try:
        return int(raw)
    except ValueError:
        raise ValueError('Vị trí phải là số nguyên') from None


def main():
    route = make_route()
    while True:
        print('\n===== AHAMOVE - LỘ TRÌNH HÔM NAY =====')
        print('1. Xem lộ trình\n2. Chèn điểm dừng\n3. Xóa điểm dừng\n4. Sắp lại lộ trình\n5. Thoát')
        try:
            choice = input('Chọn chức năng (1-5): ').strip()
            if choice == '1':
                print(' -> '.join(f'{i}. {name}' for i, name in enumerate(route, 1)) if route else 'Lộ trình rỗng.')
            elif choice == '2':
                raw = input('Vị trí chèn: ')
                name = input('Tên điểm dừng: ')
                position = parse_position(raw)
                count = insert_stop(route, position, name)
                print(f'Đã chèn vào vị trí {position} (dịch {count} điểm).')
            elif choice == '3':
                position = parse_position(input('Vị trí xóa: '))
                name, count = remove_stop(route, position)
                print(f'Đã xóa {name} (dịch {count} điểm).')
            elif choice == '4':
                print('1. Đảo ngược  2. Bắt đầu từ điểm thứ k')
                action = input('Chọn thao tác: ').strip()
                if action == '1':
                    count = reverse_route(route)
                    print(f'Đã đảo ngược lộ trình (đổi chỗ {count} lần).')
                elif action == '2':
                    k = parse_position(input('Bắt đầu từ điểm thứ: '))
                    count = rotate_route(route, k)
                    print(f'Đã xoay lộ trình từ điểm thứ {k} (đổi chỗ {count} lần).')
                else:
                    print('Lỗi: Thao tác không hợp lệ')
            elif choice == '5':
                print('Tạm biệt!')
                break
            else:
                print('Lỗi: Chức năng không hợp lệ')
        except ValueError as error:
            print(f'Lỗi: {error}')
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == '__main__':
    main()
