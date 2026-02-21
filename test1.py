import os
import json

# 数据文件路径
DATA_FILE = r"E:\information_for_test2.json"

# 初始化数据结构
def init_data():
    """初始化数据（若文件不存在则创建）"""
    if not os.path.exists(DATA_FILE):
        data = {
            "products": [],  # 产品列表：[{"id": "P001", "name": "商品A"}]
            "shelves": [],   # 货架列表：[{"id": "S001", "name": "货架1"}]
            "inventory": []  # 库存列表：[{"product_id": "P001", "shelf_id": "S001", "count": 10}]
        }
        save_data(data)
    return load_data()

# 加载数据
def load_data():
    """从文件加载数据"""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# 保存数据
def save_data(data):
    """将数据保存到文件"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 1. 增加产品信息
def add_product(data):
    product_id = input("请输入产品编号：")
    product_name = input("请输入产品名称：")
    # 检查编号是否重复
    for p in data["products"]:
        if p["id"] == product_id:
            print("错误：产品编号已存在！")
            return
    data["products"].append({"id": product_id, "name": product_name})
    save_data(data)
    print("产品添加成功！")

# 2. 产品信息报表
def show_products(data):
    print("\n===== 产品信息报表 =====")
    if not data["products"]:
        print("暂无产品信息")
        return
    for p in data["products"]:
        print(f"编号：{p['id']}，名称：{p['name']}")

# 3. 增加货架位置
def add_shelf(data):
    shelf_id = input("请输入货架编号：")
    shelf_name = input("请输入货架名称：")
    # 检查编号是否重复
    for s in data["shelves"]:
        if s["id"] == shelf_id:
            print("错误：货架编号已存在！")
            return
    data["shelves"].append({"id": shelf_id, "name": shelf_name})
    save_data(data)
    print("货架添加成功！")

# 4. 货架位置报表
def show_shelves(data):
    print("\n===== 货架信息报表 =====")
    if not data["shelves"]:
        print("暂无货架信息")
        return
    for s in data["shelves"]:
        print(f"编号：{s['id']}，名称：{s['name']}")

# 5. 商品入库管理
def stock_in(data):
    product_id = input("请输入入库产品编号：")
    shelf_id = input("请输入存放货架编号：")
    count = int(input("请输入入库数量："))
    
    # 检查产品和货架是否存在
    product_exist = any(p["id"] == product_id for p in data["products"])
    shelf_exist = any(s["id"] == shelf_id for s in data["shelves"])
    if not product_exist:
        print("错误：产品不存在！")
        return
    if not shelf_exist:
        print("错误：货架不存在！")
        return
    
    # 更新库存
    for inv in data["inventory"]:
        if inv["product_id"] == product_id and inv["shelf_id"] == shelf_id:
            inv["count"] += count
            save_data(data)
            print("入库成功！")
            return
    # 若无库存记录则新增
    data["inventory"].append({
        "product_id": product_id,
        "shelf_id": shelf_id,
        "count": count
    })
    save_data(data)
    print("入库成功！")

# 6. 商品出库管理
def stock_out(data):
    product_id = input("请输入出库产品编号：")
    shelf_id = input("请输入存放货架编号：")
    count = int(input("请输入出库数量："))
    
    # 检查库存是否存在
    for inv in data["inventory"]:
        if inv["product_id"] == product_id and inv["shelf_id"] == shelf_id:
            if inv["count"] >= count:
                inv["count"] -= count
                # 数量为0则删除记录
                if inv["count"] == 0:
                    data["inventory"].remove(inv)
                save_data(data)
                print("出库成功！")
            else:
                print("错误：库存不足！")
            return
    print("错误：该产品在对应货架无库存！")

# 7. 商品库存信息报表
def show_inventory(data):
    print("\n===== 库存信息报表 =====")
    if not data["inventory"]:
        print("暂无库存信息")
        return
    # 关联产品和货架名称
    product_map = {p["id"]: p["name"] for p in data["products"]}
    shelf_map = {s["id"]: s["name"] for s in data["shelves"]}
    for inv in data["inventory"]:
        print(f"产品：{product_map[inv['product_id']]}（{inv['product_id']}），"
              f"货架：{shelf_map[inv['shelf_id']]}（{inv['shelf_id']}），"
              f"库存数量：{inv['count']}")

# 主菜单
def main():
    data = init_data()
    while True:
        print("\n---------库存信息管理系统---------")
        print("| 1: 增加产品信息               |")
        print("| 2: 产品信息报表               |")
        print("| 3: 增加货架位置               |")
        print("| 4: 货架位置报表               |")
        print("| 5: 商品入库管理               |")
        print("| 6: 商品出库管理               |")
        print("| 7: 商品库存信息报表           |")
        print("| 0: 退出                       |")
        print("---------------------------------")
        
        choice = input("请输入操作编号：")
        if choice == "1":
            add_product(data)
        elif choice == "2":
            show_products(data)
        elif choice == "3":
            add_shelf(data)
        elif choice == "4":
            show_shelves(data)
        elif choice == "5":
            stock_in(data)
        elif choice == "6":
            stock_out(data)
        elif choice == "7":
            show_inventory(data)
        elif choice == "0":
            print("系统已退出")
            break
        else:
            print("无效操作，请重新输入！")

if __name__ == "__main__":
    main()1
    