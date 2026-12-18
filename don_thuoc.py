"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def _clean_phone(phone_text):
    if not isinstance(phone_text, str):
        return ""
    return "".join(phone_text.split())


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    if not isinstance(text, str):
        raise ValueError(f"Dòng thuốc sai dạng: {text}")

    items = []
    seen = set()

    for part in text.split(","):
        item_text = part.strip()
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s+[xX]\s*(\d+)", item_text)
        if match is None:
            raise ValueError(f"Dòng thuốc sai dạng: {item_text}")

        code = match.group(1).upper()
        quantity = int(match.group(2))
        if not 1 <= quantity <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {item_text}")
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        items.append((code, quantity))

    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = _clean_phone(phone_text)
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    items = parse_items(items_text)
    order_code = f"DT{book['next']:04d}"
    book["orders"][order_code] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_code)
    book["next"] += 1
    return order_code


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _clean_phone(phone_text)
    order_codes = book["by_phone"].get(phone)
    if not order_codes:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return order_codes[:]


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_codes = orders_of(book, phone_text)
    totals = {}

    for order_code in order_codes:
        for medicine, quantity in book["orders"][order_code]["items"]:
            totals[medicine] = totals.get(medicine, 0) + quantity

    best_medicine = None
    best_quantity = 0
    for medicine, quantity in totals.items():
        if quantity > best_quantity:
            best_medicine = medicine
            best_quantity = quantity

    return best_medicine, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_code = order_text.strip().upper() if isinstance(order_text, str) else ""
    order = book["orders"].get(order_code)
    if order is None:
        raise ValueError(f"Không có đơn {order_code}")

    phone = order["phone"]
    del book["orders"][order_code]
    phone_orders = book["by_phone"][phone]
    phone_orders.remove(order_code)
    if not phone_orders:
        del book["by_phone"][phone]

    return phone