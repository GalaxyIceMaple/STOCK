import json
import pandas as pd

# 1. 读取 JSON 文件
with open("688480.nsi", "r", encoding="utf-8") as f:
    data = json.load(f)

# 2. 找到我们想要的两个表格
def find_table(tables, position):
    return next((t for t in tables if t["position"] == position), None)

profit_table = find_table(data["tables"], "合并利润表")
cashflow_table = find_table(data["tables"], "合并现金流量表")

# 3. 转换为 DataFrame 表格对象
df_profit = pd.DataFrame(profit_table["rows"], columns=profit_table["headers"])
df_cashflow = pd.DataFrame(cashflow_table["rows"], columns=cashflow_table["headers"])
header_line = ", ".join([f'"{col}"' for col in df_profit.columns])

# 4. 处理输出行格式
def format_row(row):
    result = []
    for val in row:
        if pd.isna(val):
            result.append("null")
        else:
            result.append(f'"{val}"')
    return ", ".join(result)

formatted_lines_profit = [header_line]+[format_row(row) for _, row in df_profit.iterrows()]
formatted_lines_cashflow = [header_line]+[format_row(row) for _, row in df_cashflow.iterrows()]

# 5. 保存为 CSV 文件
with open("688480_合并利润表.csv", "w", encoding="utf-8") as f:
    for line in formatted_lines_profit:
        f.write(line + "\n")

with open("688480_合并现金流量表.csv", "w", encoding="utf-8") as f:
    for line in formatted_lines_cashflow:
        f.write(line + "\n")

print("导出完成")