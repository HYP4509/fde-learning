# 第一周 Python 基础练习：HR 场景

# 1. 变量：员工信息
name = "张三"
dept = "生产部"
salary = 6500
print(name, dept, salary)

# 2. 列表：一组员工
employees = ["张三", "李四", "王五"]
for emp in employees:
    print("员工:", emp)

# 3. 字典：员工 -> 部门
emp_dept = {"张三": "生产部", "李四": "质量部", "王五": "生产部"}

# 4. 函数：统计某部门人数
def count_dept(mapping, target):
    n = 0
    for emp, d in mapping.items():
        if d == target:
            n += 1
    return n

print("生产部人数:", count_dept(emp_dept, "生产部"))