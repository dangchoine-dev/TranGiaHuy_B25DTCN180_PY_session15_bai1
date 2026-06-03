inventory_stock = 100
total_revenue = 0.0
def add_stock():
    global inventory_stock
    try:
        amount = int(input("nhập số lượng sản phẩm muốn thêm: "))
        if amount <= 0:
            print("dữ liệu nhập vào phải lớn hơn 0.")
        else:
            inventory_stock += amount
            print(f"dã nhập thành công {amount} sản phẩm.")
            print(f"tồn kho hiện tại: {inventory_stock}")

    except:
        print("dữ liệu nhập vào phải lớn hơn 0.")
def process_sale(quantity):
    if quantity > inventory_stock:
        print(
            f"lỗi: không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False
    return True
def calculate_final_price(quantity, price):
    subtotal = quantity * price
    if subtotal >= 1000:
        discount = subtotal * 0.1
    else:
        discount = 0
    vat = (subtotal - discount) * 0.08
    final_total = subtotal - discount + vat
    print("-> hóa đơn chi tiết:")
    print(f"số lượng: {quantity} | Đơn giá: ${price}")
    print(f"tạm tính: ${subtotal}")
    print(f"giảm giá (10%): ${discount}")
    print(f"thuế VAT (8%): ${vat}")
    print(f"tổng thanh toán: ${final_total}")
    return final_total
def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"tổng doanh thu: ${total_revenue}")
while True:
    choice = input("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4):
""")
    match choice:
        case "1":
            add_stock()
        case "2":
            try:
                quantity = int(input("nhập số lượng mua: "))
                price = float(input("nhập đơn giá ($): "))
                if quantity <= 0 or price <= 0:
                    print("dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                if process_sale(quantity):
                    final_total = calculate_final_price(quantity, price)
                    inventory_stock -= quantity
                    total_revenue += final_total
                    print("dã bán thành công!")
            except:
                print("dữ liệu nhập vào phải lớn hơn 0.")
        case "3":
            print_report()
        case "4":
            print("thoát chương trình!")
            break
        case _:
            print("lựa chọn không hợp lệ.")