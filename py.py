import json
import csv

# 1. 读取 JSON 文件
with open("688343.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 2. 查找目标表格
def find_table_by_name(tables, name):
    for table in tables:
        if table.get("name") == name:
            return table
    return None

profit_table = find_table_by_name(data["tables"], "合并利润表")
cashflow_table = find_table_by_name(data["tables"], "合并现金流量表")

# 打印或使用数据
print("利润表:")
for key, value in profit_table.items():
    print(f"{key}: {value}")

print("\n现金流量表:")
for key, value in cashflow_table.items():
    print(f"{key}: {value}")

# 3. 写入 CSV 文件
def write_csv(filename, headers, rows):
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL,na_rep="null")
        writer.writerow(headers)
        writer.writerows(rows)

write_csv("688343_合并利润表.csv", profit_table["headers"], profit_table["rows"])
write_csv("688343_合并现金流量表.csv", cashflow_table["headers"], cashflow_table["rows"])
