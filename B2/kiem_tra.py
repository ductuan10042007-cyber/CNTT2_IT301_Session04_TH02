from main import (
    clean,
    luhn_sum,
    is_valid,
    calculate_check_digit,
    create_waybill,
    split_codes,
    invalid_codes
)

from van_don import make_parcels, receive


def test_clean():
    assert clean("jt 8402-1937-52") == "JT8402193752"
    assert clean("") == ""
    assert clean("JT123") == "JT123"
    return True


def test_luhn():
    assert luhn_sum("8402193752") == 40
    assert luhn_sum("2604559019") % 10 == 0
    return True


def test_validate():
    assert is_valid("JT8402193752")
    assert not is_valid("JT8402193753")
    assert not is_valid("JT123")
    assert not is_valid("AB8402193752")
    assert not is_valid("JT84021937A2")
    return True


def test_create_waybill():
    assert create_waybill("260455901") == "JT2604559019"
    assert create_waybill("123") is None
    return True


def test_split_codes():
    assert split_codes("JT8402193752,JT2604559019") == [
        "JT8402193752",
        "JT2604559019"
    ]

    assert split_codes("") == []
    return True


def test_invalid_codes():
    codes = [
        "JT8402193752",
        "JT8402193753",
        "JT2604559019"
    ]

    assert invalid_codes(codes) == ["JT8402193753"]
    assert invalid_codes([]) == []
    return True


def test_receive():
    parcels = make_parcels()

    old_length = len(parcels)

    receive(parcels, "JT8402193752", "Nguyen Van An")

    assert len(parcels) == old_length

    receive(parcels, "JT1111111111", "")

    assert len(parcels) == old_length

    return True


def main():
    tests = [
        test_clean,
        test_luhn,
        test_validate,
        test_create_waybill,
        test_split_codes,
        test_invalid_codes,
        test_receive
    ]

    passed = 0

    for index, test in enumerate(tests, start=1):
        try:
            if test():
                print(f"Mục {index}: ĐẠT")
                passed += 1
        except AssertionError:
            print(f"Mục {index}: KHÔNG ĐẠT")
        except Exception as error:
            print(f"Mục {index}: LỖI - {error}")

    print(f"Kết quả: {passed}/{len(tests)} mục đạt.")


if __name__ == "__main__":
    main()