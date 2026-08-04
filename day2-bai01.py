orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

tong_doanh_thu = 0
count_sl = 0
Flag_is_suspicious = False

max_value = orders[0]["price"]
min_value = orders[0]["price"]

for item in orders:
    tong_doanh_thu += item["price"]

    if item["price"] > 15000000:
        count_sl += 1

    if item["price"] > max_value:
        max_value = item["price"]

    if item["price"] < min_value:
        min_value = item["price"]

    if item["price"] > 50000000:
        Flag_is_suspicious = True

print("Tong:", tong_doanh_thu)
print("Dem:", count_sl)
print("Gia tri max:", max_value)
print("Gia tri min:", min_value)
print(Flag_is_suspicious)