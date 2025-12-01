import sqlite3

# 连接到SQLite数据库
conn = sqlite3.connect('sms_platform.db')
cursor = conn.cursor()

# 查询管理员数据
cursor.execute('SELECT * FROM users WHERE username = ?', ('admin',))
admin_data = cursor.fetchall()

# 关闭数据库连接
conn.close()

# 验证数据是否存在
if admin_data:
    print("管理员数据已成功添加！")
    print("管理员信息：")
    print(f"ID: {admin_data[0][0]}")
    print(f"用户名: {admin_data[0][1]}")
    print(f"邮箱: {admin_data[0][2]}")
    print(f"电话: {admin_data[0][3]}")
    print(f"密码: {admin_data[0][4]}")
    print(f"状态: {admin_data[0][5]}")
else:
    print("管理员数据添加失败！")