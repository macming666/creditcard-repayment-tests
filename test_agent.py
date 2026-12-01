import os
import json
from openai import OpenAI

# 1. 读取 Key
with open("apikey.txt", "r", encoding="utf-8") as f:
    api_key = f.read().strip()

client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

# 2. 定义我们的“假工具”（告诉大模型：你有这个能力）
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

# 3. 定义测试用例集（数据驱动思维）
# 第一条：正常查询
# 第二条：信息缺失，看 AI 会怎么处理
test_cases = [
    {"prompt": "帮我查一下我尾号是 8888 的信用卡，这期要还多少钱？", "expect_tool_call": True},
    {"prompt": "你好，请问今天天气怎么样？", "expect_tool_call": False} 
]

print("开始测试 Agent 的工具调用逻辑...\n")

for case in test_cases:
    print(f"用户提问: {case['prompt']}")
    
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": case['prompt']}],
        tools=tools
    )

    message = response.choices[0].message
    
    # 提取 Agent 的决策：它有没有调用工具？
    tool_calls = message.tool_calls
    
    # ====== 核心断言 ======
    if case["expect_tool_call"]:
        assert tool_calls is not None, "预期调用工具，但 AI 没调用！"
        
        # 检查调用的工具名对不对
        assert tool_calls[0].function.name == "query_credit_card_bill"
        
        # 检查传的参数对不对（提取 JSON 字符串）
        args = json.loads(tool_calls[0].function.arguments)
        assert args["card_number"] == "8888", f"参数提取错误，AI 传的是: {args}"
        
        print(f"  ✅ 测试通过：成功调用了工具，且参数提取正确（卡号 {args['card_number']}）\n")
        
    else:
        assert tool_calls is None, f"预期不调用工具，但 AI 却调用了！"
        print(f"  ✅ 测试通过：正确识别闲聊，没有瞎调用接口\n")