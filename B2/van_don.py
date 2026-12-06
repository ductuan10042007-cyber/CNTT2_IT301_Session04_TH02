def make_parcels():
    return [
        {
            "code": "JT8402193752",
            "receiver": "Nguyen Van An"
        },
        {
            "code": "JT2604559019",
            "receiver": "Tran Van Binh"
        },
        {
            "code": "JT1234567897",
            "receiver": "Le Thi Hoa"
        }
    ]


def receive(parcels, code, receiver):
    if receiver.strip() == "":
        print("Lỗi: Người nhận không được để trống.")
        return parcels

    if any(parcel["code"] == code for parcel in parcels):
        print("Lỗi: Mã vận đơn đã được nhận.")
        return parcels

    parcels.append({
        "code": code,
        "receiver": receiver.strip()
    })

    print(f"Đã nhận đơn {code} cho {receiver.strip()}.")
    return parcels