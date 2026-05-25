student_name = " nguYEn vAn a "
email = "student01@gmail.com"
student_code = " rk-001-python "

new_name = student_name.strip().title()
new_code = student_code.strip().upper()
new_email = email.strip()


print("Ho ten:", new_name)
print("Mã học viên:", new_code)
print("Email:", new_email)

# tại vì dùng phương thức không ảnh hưởng nên biến chứa chuỗi gốc nên hiển thị vẫn chỉ là chuỗi đấy nên ta có 2 cách
# 1 là tạo biến để chứa chuỗi mới khi sử dụng phương thức 
# 2 là sử dụng print và biến chứa chuỗi bên trong sử dụng phương thức