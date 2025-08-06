import os
import re
import json

folder_path = "."
output_path = "."
os.makedirs(output_path, exist_ok=True)

# 提取包含关键字的表结构
def extract_table_blocks(text, keyword):
    pattern = (
        r'"name"\s*:\s*"[^"]*' + re.escape(keyword) + r'[^"]*"' +
        r'[\s\S]*?"headers"\s*:\s*(\[[\s\S]+?\])' +
        r'\s*,\s*"rows"\s*:\s*(\[[\s\S]+?\])'
    )
    match = re.search(pattern, text)
    if match:
        return match.group(1), match.group(2)
    return None, None

# 尝试 json.loads 解析 headers
def safe_parse_headers(arr_str):
    try:
        return json.loads(arr_str)
    except:
        return []

# 强行提取 rows 中的每一行 [["..."], [...]]
def extract_rows_by_regex(rows_str):
    row_pattern = r'\[([^\[\]]+?)\]'  # 每一行最小的 [...] 结构
    matches = re.findall(row_pattern, rows_str)
    result = []
    for row_text in matches:
        cells = []
        for cell in re.findall(r'"(.*?)"|null|[\-]?\d+(?:\.\d+)?', row_text):
            if isinstance(cell, tuple):
                cell = cell[0]
            if cell == '' or cell == 'null':
                cells.append(None)
            else:
                cells.append(cell)
        result.append(cells)
    return result


# 写入 CSV
def write_csv(filename, headers, rows):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(",".join(f'"{h}"' for h in headers) + "\n")
        for row in rows:
            row_fixed = ['null' if r is None else f'"{str(r).replace("\"", "\\\"")}"' for r in row]
            f.write(",".join(row_fixed) + "\n")

# 主逻辑
for fname in os.listdir(folder_path):
    if not fname.endswith(".json"):
        continue

    path = os.path.join(folder_path, fname)
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception as e:
        print(f"❌ 读取失败: {fname} - {e}")
        continue

    base = os.path.splitext(fname)[0]
    keyword = "利润表"  

    headers_raw, rows_raw = extract_table_blocks(text, keyword)
    if headers_raw and rows_raw:
        headers = safe_parse_headers(headers_raw)
        rows = extract_rows_by_regex(rows_raw)
        if headers and rows:
            outname = f"{base}_{keyword}.csv"
            write_csv(os.path.join(output_path, outname), headers, rows)
            print(f"✅ 成功提取: {fname}")
        else:
            print(f"⚠️  [{fname}] 表存在但解析内容失败")
    else:
        print(f"⚠️  [{fname}] 未找到包含“{keyword}”的表")

print("🎉 全部处理完毕")
