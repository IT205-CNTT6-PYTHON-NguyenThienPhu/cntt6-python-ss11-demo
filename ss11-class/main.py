# numbers = (1, 2, 3, 4, 5)
# products = ("P001", "P002", "P003", "P004", "P005")
# info = ("Thiên Phú", 20, "Có người yêu", True)


# for i in range(len(info)):
#     print(info[i])

# for item in info:
#     print(item)
    
# for index, value in enumerate(info, start=1):
#     print(value)

# users = {
#     "name": "Thiên Phú",
#     "age": 19,
#     "status": "alone"
# }

# print(users["status"])
# print(users.get("names", "không có"))
# users["phone"] = "0912345678"

# for key in users.keys():
#     print()
    
# for value in users.values():
#     print(value)
    
# for key, value in users.items():
#     print(key, value)


# list_user = {"user001","user002","user003"}

# users = {
#     "user001": {"Name": "Kỳ", "age": 18},
#     "user001": {"Name": "Trân", "age": 19},
#     "user001": {"Name": "Trinh", "age": 19}
# }

# print(users.get(list_user[0].get("name")))


# Yêu cầu 1: Tạo 1 danh sách users
# Thêm 5 phần tử vào danh sách
# mỗi phần tử là 1 dict{}
# Hiển thị toàn bộ thông tin user ra màn hình
users = [
    {"id": "user001", "name": "Kỳ", "identity": "Nyc", "age": 18},
    {"id": "user003", "name": "Lộc", "identity": "Nyc","age": 19},
    {"id": "user002", "name": "Trân", "identity": "Nyc","age": 19},
    {"id": "user003", "name": "Trinh", "identity": "mmc","age": 19},
    {"id": "user003", "name": "Ly", "identity": "mmc","age": 20}
]

for user in users:
    print(f"id: {user["id"]}, Name: {user["name"]}, identity:{user["identity"]}, Age: {user["age"]}")
    

