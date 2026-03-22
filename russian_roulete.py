import random
import time

vong_quay = {
    "Trà sữa": 15,  # 15%
    "Chúc em may mắn lần sau =))": 10  # 10%
}


def quay_thuong(danh_sach_qua):
    print("🎰 ĐANG KHỞI ĐỘNG HỆ THỐNG GACHA...")
    time.sleep(1.5)

    for i in range(3, 0, -1):
        print(f"🔄 Đang quay... {i}")
        time.sleep(1)

    # Ứng dụng Dictionary: Tách Key (Tên giải) và Value (Tỷ lệ) ra
    cac_giai_thuong = list(danh_sach_qua.keys())
    ty_le_trung = list(danh_sach_qua.values())

    # Lệnh random này sẽ bốc thăm dựa trên tỷ lệ % đã thiết lập ở trên
    ket_qua = random.choices(cac_giai_thuong, weights=ty_le_trung, k=1)[0]

    print("\n🎉 TING TING! KẾT QUẢ QUAY THƯỞNG:")
    time.sleep(1)
    print(f"🎁 BẠN ĐÃ NHẬN ĐƯỢC: >>> {ket_qua} <<<")

    # Tương tác vui vẻ cuối cùng
    if "Vé Khóc" not in ket_qua:
        print("\n=> Nhanh tay chụp màn hình lại để đòi quà nhé! 🚀")
    else:
        print("\n=> Nhân phẩm hôm nay hơi suy, nhớ làm bài tập đầy đủ buổi sau phục thù nhé! 🤣")


# Gọi hàm để chạy chương trình
quay_thuong(vong_quay)