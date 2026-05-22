unit_price = float(input("Mời bạn nhập đơn giá của một sản phẩm : "))
quantity = int(input("Mời bạn nhập số lượng cần mua : "))
total_cost = 0
total_cost = unit_price * quantity
if (total_cost >= 1_000_000):
    total_cost = unit_price * 0,9
elif (total_cost < 1_000_000):
    print("Không được giảm giá")
print(total_cost)