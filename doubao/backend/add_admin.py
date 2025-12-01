import sqlite3
from passlib.context import CryptContext

# 初始化密码哈希上下文
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 连接到SQLite数据库
conn = sqlite3.connect('sms_platform.db')
cursor = conn.cursor()

# 哈希密码
hashed_password = pwd_context.hash("admin123")

# 插入管理员数据
cursor.execute(
    "INSERT INTO users (username, password, email, phone, status) VALUES (?, ?, ?, ?, ?)",
    ("admin", hashed_password, "admin@example.com", "13800138000", "active")
)

# 提交事务
conn.commit()

# 关闭数据库连接
conn.close()

print("管理员数据已成功添加！")