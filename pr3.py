def pay_ticket(available_seats, flight_revenue, BASE_PRICE):
    print('----- Chức năng đặt vé ------')
    while True:
        try:
            quantity = int(input('Nhập số lượng vé '))
            if quantity <= 0 or quantity > 50:
                print('vui lòng nhập lại')
                continue
        except ValueError:
            print('vui lòng nhập số')
            continue
        break
    while True:
        try:
            ticket_class = int(
                input('Chọn hạng vé (1: Economy, 2: Business): '))
        except ValueError:
            print('vui lòng chọn lại loại vé: ')
            continue
        match ticket_class:
            case 1:
                price = quantity * BASE_PRICE
            case 2:
                price = quantity * BASE_PRICE * 1.5
            case _:
                print('chọn 1 và 2')
                continue
        break
    print('-> xác nhận đặt vé')
    print(
        f'số lượng: {quantity} | hạng: {'Economy' if ticket_class == 1 else 'Business'}')
    print(f'tạm tính: ${price}')
    print(f'phí dịch vụ (5%): ${price*0.05}')
    print(f'tổng thanh toán {price + (price * 0.05)}')
    print(
        f'đặt ghế thành công, số ghế trống còn lại là {available_seats - quantity}')
    available_seats -= quantity
    flight_revenue = price + (price * 0.05)
    return available_seats, flight_revenue


def canel(available_seats, flight_revenue, BASE_PRICE):
    print('--- HỦY VÉ & HOÀN TIỀN ---')
    while True:
        try:
            quantity = int(input('nhập số lượng vé muons hủy: '))
            if quantity <= 0 or (quantity + available_seats) > 50:
                print('không thể hủy vé, lỗi số lượng')
                continue
        except ValueError:
            print('vui lòng nhập số')
            continue
        break
    print(
        f'Hủy vé thành công. Hệ thống đã hoàn lại: ${BASE_PRICE * quantity * 0.8} (80% giá cơ bản).')
    print(f'Ghế trống hiện tại: {available_seats + quantity}')
    flight_revenue = flight_revenue - (BASE_PRICE * quantity * 0.8)
    return available_seats, flight_revenue


def flight_status(available_seats, flight_revenue):
    """
    Hiển thị báo cáo tình trạng chuyến bay.

    Báo cáo gồm:
    - Sức chứa tối đa
    - Số ghế đã đặt
    - Số ghế còn trống
    - Tổng doanh thu hiện tại
    """

    total_seats = 50
    booked_seats = total_seats - available_seats

    print('--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---')
    print(f'Sức chứa tối đa: {total_seats}')
    print(f'Ghế đã đặt: {booked_seats}')
    print(f'Ghế trống: {available_seats}')
    print(f'Tổng doanh thu hiện tại: ${flight_revenue}')


def main():
    available_seats = 50
    flight_revenue = 0.0
    BASE_PRICE = 2000.0
    while True:
        print('''
            ============= SKYBOOKING SYSTEM =============
                Chuyến bay: VN2026 | Khởi hành: Hà Nội
                1. Đặt vé máy bay
                2. Hủy vé & Hoàn tiền
                3. Xem tình trạng chuyến bay
                4. Đóng hệ thống
            =============================================
            ''')
        try:
            choice = int(input('Chọn chức năng (1-4): '))
        except ValueError:
            print('vui lòng nhập số')
            continue
        match choice:
            case 1:
                available_seats, flight_revenue = pay_ticket(
                    available_seats, flight_revenue, BASE_PRICE)
            case 2:
                available_seats, flight_revenue = canel(
                    available_seats, flight_revenue, BASE_PRICE)
            case 3:
                flight_status(available_seats, flight_revenue)
            case 4:
                break
            case _:
                print('chọn từ 1-4 ')


main()
