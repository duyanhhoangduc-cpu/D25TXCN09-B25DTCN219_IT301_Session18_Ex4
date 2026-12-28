"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

import re


GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat_error = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    if not isinstance(text, str):
        raise ValueError(seat_error)

    match = re.fullmatch(r"([1-9][0-9]?)([A-Fa-f])", text.strip())
    if not match:
        raise ValueError(seat_error)

    row = int(match.group(1))
    letter = match.group(2).upper()
    if row < 1 or row > 40:
        raise ValueError(seat_error)
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    if not isinstance(name, str):
        raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")

    normalized = name.strip().casefold()
    for rank, group in enumerate(GROUPS):
        if normalized == group.casefold():
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    if not isinstance(ticket, str):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    normalized_ticket = ticket.strip().upper()
    if not re.fullmatch(r"VJ[0-9]{4}", normalized_ticket):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for passenger in passengers:
        if passenger[0].upper() == normalized_ticket:
            raise ValueError("Hành khách đã check-in: " + normalized_ticket)

    rank = group_rank(group)
    normalized_group = GROUPS[rank]
    row, letter = parse_seat(seat)
    normalized_seat = str(row) + letter

    for passenger in passengers:
        if passenger[2].upper() == normalized_seat:
            raise ValueError("Ghế " + normalized_seat + " đã có người")

    passengers.append([normalized_ticket, normalized_group, normalized_seat])
    return normalized_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Mỗi phần tử trong bản chép là [mã vé, nhóm, ghế]
    result = [passenger[:] for passenger in passengers]

    for i in range(1, len(result)):
        current = result[i]
        rank = group_rank(current[1])
        row, letter = parse_seat(current[2])
        j = i - 1

        while j >= 0:
            previous = result[j]
            previous_rank = group_rank(previous[1])
            previous_row, previous_letter = parse_seat(previous[2])

            current_key_before_previous = (
                rank < previous_rank
                or (rank == previous_rank and row > previous_row)
                or (rank == previous_rank and row == previous_row and letter < previous_letter)
            )
            if not current_key_before_previous:
                break

            result[j + 1] = previous
            j -= 1

        result[j + 1] = current

    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    k_text = str(k_text).strip()
    if not re.fullmatch(r"[0-9]+", k_text):
        raise ValueError("Số khách phải từ 1 đến " + str(n))
    k = int(k_text)

    if k < 1 or k > n:
        raise ValueError("Số khách phải từ 1 đến " + str(n))

    ordered = boarding_order(passengers)
    ticket_list = []
    for passenger in ordered[:k]:
        ticket_list.append(passenger[0])

    remaining = []
    boarded_tickets = set(ticket_list)
    for passenger in passengers:
        if passenger[0] not in boarded_tickets:
            remaining.append(passenger)
    passengers[:] = remaining
    return ticket_list