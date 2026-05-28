stock = int(input("Hay nhap vao so luong ton kho!"));

if stock >= 50:
    print("Tình trạng: Hàng đầy kho");
elif 10 <= stock < 50:
    print("Tình trạng: Mức an toàn");
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm");