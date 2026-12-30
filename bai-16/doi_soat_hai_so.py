"""Đối soát hóa đơn gộp với hai sổ đã xếp trên iVIVU: hai con trỏ đi trên hai list, bảng băm để so sánh."""


def match_brute(rooms, extras, invoice):
    """Vét cạn để đối chiếu: trả (i, j) đầu tiên với rooms[i] + extras[j] == invoice, hoặc None."""
    for i, room in enumerate(rooms):
        for j, extra in enumerate(extras):
            if room + extra == invoice:
                return (i, j)
    return None


def match_two_pointers(rooms, extras, invoice):
    """Hai list đã xếp tăng dần: i đi từ đầu rooms, j đi từ cuối extras; trả ((i, j), số bước) hoặc (None, số bước)."""
    i, j = 0, len(extras) - 1
    so_buoc = 0
    while i < len(rooms) and j >= 0:
        so_buoc += 1
        tong = rooms[i] + extras[j]
        if tong == invoice:
            return (i, j), so_buoc
        if tong < invoice:
            i += 1
        else:
            j -= 1
    return None, so_buoc


def match_hash(rooms, extras, invoice):
    """Không cần hai sổ đã xếp: ghi mọi khoản của extras vào từ điển (giá trị -> vị trí đầu tiên), rồi duyệt rooms một lượt; trả (i, j) hoặc None."""
    vi_tri = {}
    for j, extra in enumerate(extras):
        if extra not in vi_tri:
            vi_tri[extra] = j
    for i, room in enumerate(rooms):
        can = invoice - room
        if can in vi_tri:
            return (i, vi_tri[can])
    return None


def match_line(rooms, extras, invoice):
    """Dòng đối soát dùng kết quả của hai con trỏ: "Hóa đơn 1080: tiền phòng 700 + phụ thu 380, 5 bước" hoặc "Hóa đơn 2000: không khớp, 6 bước"."""
    pair, so_buoc = match_two_pointers(rooms, extras, invoice)
    if pair is None:
        return "Hóa đơn %d: không khớp, %d bước" % (invoice, so_buoc)
    i, j = pair
    return "Hóa đơn %d: tiền phòng %d + phụ thu %d, %d bước" % (invoice, rooms[i], extras[j], so_buoc)


if __name__ == "__main__":
    rooms = [300, 450, 450, 700, 900, 1200]
    extras = [50, 120, 200, 380, 500]
    for invoice in [1080, 500, 900, 2000, 100]:
        print(match_line(rooms, extras, invoice))
    print(match_brute(rooms, extras, 900), match_hash(rooms, extras, 900))
    print(match_line([400], [400], 800), "|", match_line([], extras, 500), "|", match_line(rooms, [], 500))
