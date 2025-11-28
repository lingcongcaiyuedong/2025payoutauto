from pymongo import MongoClient
import urllib.parse
# 连接MongoDB
client = MongoClient(
    host="47.251.5.96",  # 主机地址，对应 Navicat 里的“主机”
    port=27017,  # 端口，对应 Navicat 里的“端口”
    username="root",  # 用户名，对应 Navicat 里的“用户名”
    password="6r7Jb0LIMvTN5yuxVvTX",  # 密码，对应 Navicat 里配置的密码
    authSource="admin"  # 验证数据库，对应 Navicat 里的“验证数据库”
)

try:

    # 选择数据库和集合
    db = client['snail_xtg_payout']
    collection = db['h5_payout_user_bind_data']

    # 查询条件
    query = {"uniqueId": {"$regex": "4242"}, "productId": 9021}

    # 1. 先查询数据是否存在
    existing_data = collection.find_one(query)

    if existing_data:
        print(f"找到匹配记录: {existing_data.get('_id')}")

        # 2. 确认是否执行删除
        confirm = input("是否继续删除? (y/n): ").strip().lower()

        if confirm == 'y':
            # 执行删除操作
            result = collection.delete_many(query)
            print(f"成功删除 {result.deleted_count} 条记录")
        else:
            print("已取消删除操作")
    else:
        print("未找到匹配的记录，无需删除")

except Exception as e:
    print(f"操作失败: {e}")
finally:
    # 关闭连接
    client.close()
    print("已关闭MongoDB连接")

