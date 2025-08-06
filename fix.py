import re
import json

def try_fix_json(text: str) -> str:
    # 去掉非法 BOM 或控制字符
    text = text.strip().replace('\ufeff', '')

    # 替换单引号为双引号（危险，慎用）
    text = re.sub(r"'", '"', text)

    # 替换 Python None/True/False → JSON
    text = text.replace("None", "null").replace("True", "true").replace("False", "false")

    # 去掉多余的逗号，例如：[1,2,3,]
    text = re.sub(r',(\s*[\]}])', r'\1', text)

    # 可能存在未闭合的 JSON 数组或对象 → 尝试补上
    # 补右括号：检查数量是否对称
    left_braces = text.count('{')
    right_braces = text.count('}')
    if right_braces < left_braces:
        text += '}' * (left_braces - right_braces)

    left_brackets = text.count('[')
    right_brackets = text.count(']')
    if right_brackets < left_brackets:
        text += ']' * (left_brackets - right_brackets)

    return text

# 示例使用
with open("./5/688728.json", "r", encoding="utf-8") as f:
    raw = f.read()

fixed_text = try_fix_json(raw)

try:
    data = json.loads(fixed_text)
    print("✅ 修复后解析成功")
except Exception as e:
    print("❌ 修复失败:", e)
