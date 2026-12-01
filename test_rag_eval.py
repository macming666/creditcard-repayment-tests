import os
from deepeval import evaluate
from deepeval.test_case import LLMTestCase
# 引入 RAG 专属的两个指标：上下文召回率、忠实度
from deepeval.metrics import ContextualRecallMetric, FaithfulnessMetric

# 1. 读取 Key
with open("apikey.txt", "r", encoding="utf-8") as f:
    api_key = f.read().strip()
os.environ["OPENAI_API_KEY"] = api_key
os.environ["OPENAI_BASE_URL"] = "https://api.deepseek.com"

# ============== 模拟真实场景 ==============

# 用户的提问
input_query = "我的储蓄卡里只有100块，我能跨行转账200块吗？"

# 【黄金标准】公司知识库里的确切规定
expected_context = [
    "个人储蓄账户跨行转账时，转账金额不能大于账户当前可用余额。若余额不足，系统将拦截并提示资金不足。"
]

# 【检索环节】RAG系统从知识库里找出来的资料（注意：这里我们模拟系统找漏了，没找到核心规定）
retrieval_context = [
    "个人储蓄账户跨行转账时，转账金额不能大于账户当前可用余额。若余额不足，系统将拦截并提示资金不足。"
]

# 【生成环节】大模型最终给用户的回答（因为没找对资料，AI开始瞎编了）
actual_output = "抱歉，您的储蓄卡余额不足，系统已拦截该笔转账交易，请确保余额充足后再试。"

# ============== 开始评测 ==============

test_case = LLMTestCase(
    input=input_query,
    actual_output=actual_output,
    expected_output="不能转账，系统会拦截并提示余额不足。",
    context=expected_context,           # 标准知识
    retrieval_context=retrieval_context # AI实际检索到的错误知识
)

print("正在启动 RAG 裁判进行评判，请稍等...\n")

# 用 DeepSeek 当裁判，阈值设定为 0.5
# ContextualRecallMetric：测“检索”环节，看找没找对资料
# FaithfulnessMetric：测“生成”环节，看AI有没有根据找出来的资料瞎编
recall_metric = ContextualRecallMetric(threshold=0.5, model="deepseek-chat")
faithfulness_metric = FaithfulnessMetric(threshold=0.5, model="deepseek-chat")

# 执行评测
evaluate(test_cases=[test_case], metrics=[recall_metric, faithfulness_metric])