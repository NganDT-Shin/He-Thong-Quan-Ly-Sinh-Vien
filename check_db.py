"""
Script kiểm tra bảng tk_xettuyen
"""
import pymysql

conn = pymysql.connect(
    host='localhost',
    user='root',
    password='',
    database='he_thong_quan_ly_sinh_vien'
)

cursor = conn.cursor()

print("=== CẤU TRÚC BẢNG tk_xettuyen ===")
cursor.execute("DESCRIBE tk_xettuyen")
for col in cursor.fetchall():
    print(f"  {col[0]}: {col[1]}")

print("\n=== DỮ LIỆU BẢNG tk_xettuyen ===")
cursor.execute("SELECT * FROM tk_xettuyen LIMIT 5")
rows = cursor.fetchall()
if rows:
    for row in rows:
        print(f"  {row}")
else:
    print("  (Trống)")

conn.close()
