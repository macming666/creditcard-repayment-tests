import os
from deepeval import evaluate
from deepeval.metrics import HallucinationMetric
from deepeval.test_case import LLMTestCase

# 1. 读取你的 DeepSeek Key
with open("apikey.txt", "r", encoding="utf-8") as f:
    api_key = f.read().strip()

os.environ["OPENAI_API_KEY"] = api_key
os.environ["OPENAI_BASE_URL"] = "https://api.deepseek.com"

# 2. 准备标准答案
context = [
    "信用卡挂失后，账户会冻结，无法进行消费和取现操作。但是，挂失前已出账单依然可以进行还款操作，还款资金会正常入账。"
]

# 3. 模拟被测 AI 的错误回答
actual_output = "您的信用卡挂失后，账户会被冻结，无法消费取现。但是挂失前的已出账单您依然需要进行还款，还款资金会正常入账。"

# 4. 组装测试用例
test_case = LLMTestCase(
    input="我的信用卡挂失了，这个月还需要还款吗？",
    actual_output=actual_output,
    context=context
)

print("正在启动 AI 裁判进行评判，请稍等...\n")

# 5. 使用“幻觉指标”，并明确指定用 deepseek-chat 来打分
hallucination_metric = HallucinationMetric(threshold=0.5, model="deepseek-chat")

# 6. 执行评测
evaluate(test_cases=[test_case], metrics=[hallucination_metric])