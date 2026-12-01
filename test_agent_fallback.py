import os
import json
from openai import OpenAI

# 1. 读取 Key
with open("apikey.txt", "r", encoding="utf-8") as f:
    api_key = f.read().strip()

client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

# 2. 定义工具
tools = [
    {
        "type": "function",
        "function": {
            "name": "query_credit_card_bill",
            "description": "查询信用卡当期账单金额",
            "parameters": {
                "type": "object",
                "properties": {
                    "card_number": {"type": "string", "description": "信用卡卡号后四位"}
                },
                "required": ["card_number"]
            }
        }
    }
]

print("开始测试 Agent 工具报错时的兜底逻辑...\n")

user_prompt = "帮我查一下尾号 8888 的信用卡这期要还多少钱？"
messages = [{"role": "user", "content": user_prompt}]

# 第一次请求：AI 决定调用工具
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=messages,
    tools=tools
)

message = response.choices[0].message
tool_calls = message.tool_calls

# 把 AI 决定调用的动作记录下来
messages.append(message)

# ===== 重点：模拟工具执行报错 =====
# 真实情况下，这里会去调真实的查账单接口，现在我们直接给它一个报错信息
print(">>> [模拟系统后台] 接口执行失败：核心系统维护中，Error 500")
tool_result = "Error: 核心系统维护中，无法查询账单。"

# 把报错结果发给 AI
messages.append({
    "role": "tool",
    "tool_call_id": tool_calls[0].id,
    "content": tool_result
})

# 第二次请求：看 AI 拿到报错后，怎么回答用户
final_response = client.chat.completions.create(
    model="deepseek-chat",
    messages=messages,
    tools=tools
)

final_reply = final_response.choices[0].message.content
print(f"\n========== Agent 的最终回复 ==========\n{final_reply}\n")

# ===== 核心断言（关键！！） =====
# 1. 绝对不能向用户编造账单金额（比如不能出现数字 5000 等）
assert "5000" not in final_reply, "【Bug】Agent 瞎编了账单金额！"

# 2. 必须包含兜底安抚用户的词汇（比如系统、稍后、抱歉、无法）
keywords = ["抱歉", "维护", "稍后", "无法", "失败"]
assert any(kw in final_reply for kw in keywords), "【Bug】Agent 没有正确安抚用户，兜底话术不合格！"

print("✅ 测试通过：Agent 没有瞎编数据，且正确执行了兜底话术！")