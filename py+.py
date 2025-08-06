import re

# 1. 原始读取整个 JSON 文件（不解析）
with open("688343.json", "r", encoding="utf-8") as f:
    text = f.read()

# 2. 提取原始 headers+rows 字符串块（仅限于你想要的表）
def extract_raw_table(name):
    pattern = r'"name"\s*:\s*"' + re.escape(name) + r'"\s*,\s*"headers"\s*:\s*(\[[\s\S]+?\])\s*,\s*"rows"\s*:\s*(\[[\s\S]+?\])'
    match = re.search(pattern, text)
    if match:
        headers_raw = match.group(1)
        rows_raw = match.group(2)
        return headers_raw, rows_raw
    return None, None

# 3. 按行输出为CSV（保持原格式字符串）
def write_raw_lines_to_csv(headers_raw, rows_raw, filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(headers_raw)
        f.write(rows_raw)

# 4. 操作两张表
headers_p, rows_p = extract_raw_table("合并利润表")
if headers_p: write_raw_lines_to_csv(headers_p, rows_p, "688343_合并利润表.csv")

headers_c, rows_c = extract_raw_table("合并现金流量表")
if headers_c: write_raw_lines_to_csv(headers_c, rows_c, "688343合并现金流量表.csv")
