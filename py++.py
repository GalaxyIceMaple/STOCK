import os
import json
import pandas as pd

folder_path = "./5"

def get_table_df_flexible(table_obj):
    try:
        rows = table_obj.get("rows", [])
        headers = table_obj.get("headers")

        # 如果 headers 不存在，根据最长 row 推出列数
        if not headers:
            max_len = max(len(row) for row in rows) if rows else 0
            headers = [f"列{i+1}" for i in range(max_len)]

        # 补齐或截断每行
        fixed_rows = []
        for row in rows:
            row = list(row)  # 防止 tuple
            if len(row) < len(headers):
                row += [None] * (len(headers) - len(row))
            elif len(row) > len(headers):
                row = row[:len(headers)]
            fixed_rows.append(row)

        return pd.DataFrame(fixed_rows, columns=headers)

    except Exception:
        return None

def format_row(row):
    result = []
    for val in row:
        if pd.isna(val):
            result.append("null")
        else:
            val_str = str(val).replace('"', '\\"')
            result.append(f'"{val_str}"')
    return ", ".join(result)

# 🔍 新的模糊匹配逻辑
def find_table_partial(tables, keyword):
    return next((t for t in tables if keyword in t.get("name", "")), None)

for filename in os.listdir(folder_path):
    if filename.endswith(".json"):
        filepath = os.path.join(folder_path, filename)
        name_base = os.path.splitext(filename)[0]

        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)

            tables = data.get("tables", [])

            # 模糊匹配关键字
            profit_table = find_table_partial(tables, "合并利润表")
            cashflow_table = find_table_partial(tables, "合并现金流量表")

            # 处理利润表
            df_profit = get_table_df_flexible(profit_table) if profit_table else None
            if df_profit is not None:
                header_line = ", ".join([f'"{col}"' for col in df_profit.columns])
                formatted_lines = [header_line] + [format_row(row) for _, row in df_profit.iterrows()]
                with open(os.path.join(folder_path, f"{name_base}_合并利润表.csv"), "w", encoding="utf-8") as f_out:
                    for line in formatted_lines:
                        f_out.write(line + ",\n")
            else:
                print(f"⚠️  [{filename}] 没找到包含的表")

            # 处理现金流量表
            df_cashflow = get_table_df_flexible(cashflow_table) if cashflow_table else None
            if df_cashflow is not None:
                header_line = ", ".join([f'"{col}"' for col in df_cashflow.columns])
                formatted_lines = [header_line] + [format_row(row) for _, row in df_cashflow.iterrows()]
                with open(os.path.join(folder_path, f"{name_base}_合并现金流量表.csv"), "w", encoding="utf-8") as f_out:
                    for line in formatted_lines:
                        f_out.write(line + ",\n")
            else:
                print(f"⚠️  [{filename}] 没找到包含“合并现金流量表”的表")

            print(f"✅ 处理完成: {filename}")

        except Exception as e:
            print(f"❌ 错误处理 {filename}：{e}")

print("🎉 所有文件处理完成")
