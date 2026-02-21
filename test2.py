import os

# 定义文件路径
PRODUCT_FILE = "products.txt"
SHELF_FILE = "shelves.txt"
INVENTORY_FILE = "inventory.txt"

# 确保文件存在
def ensure_file_exists(file_path):
    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            pass

ensure_file_exists(PRODUCT_FILE)
ensure_file_exists(SHELF_FILE)
ensure_file_exists(INVENTORY_FILE)

# 产品相关操作
def add_product():
    product_id = input("请输入产品编号：")
    product_name = input("请输入产品名称：")
    with open(PRODUCT_FILE, "a") as f:
        f.write(f"{product_id},{product_name}\n")
    print("产品添加成功！")

def show_products():
    print("产品信息报表：")
    print("编号\t名称")
    with open(PRODUCT_FILE, "r") as f:
        for line in f:
            product_id, product_name = line.strip().split(",")
            print(f"{product_id}\t{product_name}")

# 货架相关操作
def add_shelf():
    shelf_id = input("请输入货架编号：")
    shelf_name = input("请输入货架名称：")
    with open(SHELF_FILE, "a") as f:
        f.write(f"{shelf_id},{shelf_name}\n")
    print("货架添加成功！")

def show_shelves():
    print("货架位置报表：")
    print("编号\t名称")
    with open(SHELF_FILE, "r") as f:
        for line in f:
            shelf_id, shelf_name = line.strip().split(",")
            print(f"{shelf_id}\t{shelf_name}")

# 库存相关操作
def stock_in():
    product_id = input("请输入要入库的产品编号：")
    shelf_id = input("请输入要存放的货架编号：")
    quantity = int(input("请输入入库数量："))
    with open(INVENTORY_FILE, "a") as f:
        f.write(f"{product_id},{shelf_id},{quantity}\n")
    print("入库成功！")

def stock_out():
    product_id = input("请输入要出库的产品编号：")
    quantity = int(input("请输入出库数量："))
    # 简单处理，实际可根据需求优化
    with open(INVENTORY_FILE, "a") as f:
        f.write(f"{product_id},,{-quantity}\n")
    print("出库成功！")

def show_inventory():
    print("商品库存信息报表：")
    print("产品编号\t货架编号\t数量")
    with open(INVENTORY_FILE, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            product_id = parts[0]
            shelf_id = parts[1] if len(parts) > 1 else ""
            quantity = int(parts[2]) if len(parts) > 2 else 0
            print(f"{product_id}\t\t{shelf_id}\t\t{quantity}")

# 主菜单
def main():
    while True:
        print("-------------库存信息管理系统-------------")
        print("| 1: 增加产品信息")
        print("| 2: 产品信息报表")
        print("| 3: 增加货架位置")
        print("| 4: 货架位置报表")
        print("| 5: 商品入库管理")
        print("| 6: 商品出库管理")
        print("| 7: 商品库存信息报表")
        print("| 0: 退出")
        print("-----------------------------------------")
        choice = input("请输入选项：")
        if choice == "1":
            add_product()
        elif choice == "2":
            show_products()
        elif choice == "3":
            add_shelf()
        elif choice == "4":
            show_shelves()
        elif choice == "5":
            stock_in()
        elif choice == "6":
            stock_out()
        elif choice == "7":
            show_inventory()
        elif choice == "0":
            print("退出系统，再见！")
            break
        else:
            print("无效选项，请重新输入！")

if __name__ == "__main__":
    main()