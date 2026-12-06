from van_don import make_parcels, receive


def clean(code):
    if code == "":
        return ""

    char = code[0]

    if char.isspace() or char == "-":
        return clean(code[1:])

    return char.upper() + clean(code[1:])


def luhn_sum(digits):
    def calculate(index, double_digit):
        if index < 0:
            return 0

        digit = int(digits[index])

        if double_digit:
            digit *= 2

            if digit > 9:
                digit -= 9

        return digit + calculate(index - 1, not double_digit)

    return calculate(len(digits) - 1, False)


def is_valid(code):
    code = clean(code)

    if len(code) != 12 or code[:2] != "JT":
        return False

    digits = code[2:]

    if not digits.isdigit():
        return False

    return luhn_sum(digits) % 10 == 0


def calculate_check_digit(first_nine):
    if len(first_nine) != 9 or not first_nine.isdigit():
        return None

    total = luhn_sum("0" + first_nine)

    return (10 - total % 10) % 10


def create_waybill(first_nine):
    check_digit = calculate_check_digit(first_nine)

    if check_digit is None:
        return None

    return "JT" + first_nine + str(check_digit)


def split_codes(text):
    if text == "":
        return []

    position = text.find(",")

    if position == -1:
        return [text]

    return [text[:position]] + split_codes(text[position + 1:])


def clean_batch(codes):
    if len(codes) == 0:
        return []

    return [clean(codes[0])] + clean_batch(codes[1:])


def invalid_codes(codes):
    if len(codes) == 0:
        return []

    code = clean(codes[0])

    if not is_valid(code):
        return [code] + invalid_codes(codes[1:])

    return invalid_codes(codes[1:])


def show_menu():
    print("\n===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_code_menu():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")

    choice = input("Chọn: ")

    if choice == "1":
        code = clean(input("Mã vận đơn: "))

        if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
            print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
            return

        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")

    elif choice == "2":
        first_nine = input("9 chữ số đầu: ")

        if len(first_nine) != 9 or not first_nine.isdigit():
            print("Lỗi: Cần nhập đúng 9 chữ số.")
            return

        print(f"Mã đầy đủ: {create_waybill(first_nine)}")

    else:
        print("Lựa chọn không hợp lệ.")


def receive_order(parcels):
    code = clean(input("Mã vận đơn: "))
    receiver = input("Người nhận: ")

    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
        print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
        return parcels

    if not is_valid(code):
        print("Mã vận đơn sai chữ số kiểm tra")
        return parcels

    return receive(parcels, code, receiver)


def check_batch():
    raw_codes = input("Nhập các mã vận đơn cách nhau bởi dấu phẩy: ")

    codes = clean_batch(split_codes(raw_codes))
    wrong_codes = invalid_codes(codes)

    total = len(codes)
    valid_count = total - len(wrong_codes)

    print(f"Hợp lệ {valid_count}/{total} mã.")

    if len(wrong_codes) > 0:
        print("Mã sai: " + ", ".join(wrong_codes))


def show_parcels(parcels, index=0):
    if index >= len(parcels):
        if index == 0:
            print("Chưa có đơn nào được nhận.")
        return

    parcel = parcels[index]

    print(
        f"{index + 1}. {parcel['code']} - "
        f"Người nhận: {parcel['receiver']}"
    )

    show_parcels(parcels, index + 1)


def main():
    parcels = make_parcels()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            check_code_menu()

        elif choice == "2":
            parcels = receive_order(parcels)

        elif choice == "3":
            check_batch()

        elif choice == "4":
            show_parcels(parcels)

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()