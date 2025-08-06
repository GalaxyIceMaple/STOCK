import os
import json
import pandas as pd

folder_path = "./250716"

# 提取指定表格的 DataFrame，若异常则返回 None
def get_table_df(table_obj):
    try:
        headers = table_obj.get("headers")
        rows = table_obj.get("rows")
        if not headers or not rows:
            return None
        return pd.DataFrame(rows, columns=headers)
    except Exception as e:
        return None

# 格式化输出每一行
def format_row(row):
    result = []
    for val in row:
        if pd.isna(val):
            result.append("null")
        else:
            val_str = str(val).replace('"', '\\"')
            result.append(f'"{val_str}"')
    return ", ".join(result)

# 遍历文件夹中所有文件
for filename in os.listdir(folder_path):
    if filename.endswith(".nsi"):
        filepath = os.path.join(folder_path, filename)
        name_base = os.path.splitext(filename)[0]

        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)

            tables = data.get("tables", [])
            def find_table(position):
                return next((t for t in tables if t.get("position") == position), None)

            # 处理合并利润表
            profit_table = find_table("合并利润表")
            df_profit = get_table_df(profit_table) if profit_table else None
            if df_profit is not None:
                header_line = ", ".join([f'"{col}"' for col in df_profit.columns])
                formatted_lines = [header_line] + [format_row(row) for _, row in df_profit.iterrows()]
                with open(os.path.join(folder_path, f"{name_base}_合并利润表.csv"), "w", encoding="utf-8") as f_out:
                    for line in formatted_lines:
                        f_out.write(line + ",\n")
            else:
                print(f"⚠️  [{filename}] 合并利润表 缺失或结构不完整，已跳过")

            # 处理合并现金流量表
            cashflow_table = find_table("合并现金流量表")
            df_cashflow = get_table_df(cashflow_table) if cashflow_table else None
            if df_cashflow is not None:
                header_line = ", ".join([f'"{col}"' for col in df_cashflow.columns])
                formatted_lines = [header_line] + [format_row(row) for _, row in df_cashflow.iterrows()]
                with open(os.path.join(folder_path, f"{name_base}_合并现金流量表.csv"), "w", encoding="utf-8") as f_out:
                    for line in formatted_lines:
                        f_out.write(line + ",\n")
            else:
                print(f"⚠️  [{filename}] 合并现金流量表 缺失或结构不完整，已跳过")

            print(f"✅ 处理完成: {filename}")

        except Exception as e:
            print(f"❌ 处理失败: {filename}，错误：{e}")

print("🎉 所有文件处理完成！")
