"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""
DIGITS = "0123456789"

def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    if digits == "":
        return None
    last_digit = DIGITS.find(digits[-1])
    if last_digit == -1:
        return None
    if len(digits) == 1:
        return last_digit

    prefix_value = digits_value(digits[:-1])
    if prefix_value is None:
        return None
    return prefix_value * 10 + last_digit

def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""
    text = text.strip()
    if text.endswith("đ"):
        text = text[:-1].strip()
    if text == "":
        return None
    if "." not in text:
        return digits_value(text)
    groups = text.split(".")
    if not 1 <= len(groups[0]) <= 3 or digits_value(groups[0]) is None:
        return None
    for group in groups[1:]:
        if len(group) != 3 or digits_value(group) is None:
            return None
    return digits_value("".join(groups))
def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""
    if not texts:
        return 0, 0

    amount = parse_amount(texts[0])
    subtotal, invalid_count = total_amounts(texts[1:])
    if amount is None:
        return subtotal, invalid_count + 1
    return subtotal + amount, invalid_count

if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
