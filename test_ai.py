import os
from openai import OpenAI

# 升级版：直接读取你放在同目录下的 apikey.txt 文件
try:
    with open("apikey.txt", "r", encoding="utf-8") as f:
        # 读取里面的内容，并去掉前后的空格和换行
        api_key = f.read().strip()
except FileNotFoundError:
    print("错误：找不到 apikey.txt 文件，请确认它和代码在同一个文件夹里。")
    exit()

# 初始化客户端
client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

# 发送请求给 AI
prompt = "你是一个资深的软件测试工程师。请针对“信用卡还款功能”设计一条异常测试用例。要求包含：用例标题、前置条件、操作步骤、预期结果。字数控制在100字以内。"

print("正在请求 AI，请稍等...\n")

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": prompt}]
)

print("========== AI 生成的测试用例 ==========")
print(response.choices[0].message.content)