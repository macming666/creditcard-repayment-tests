# 信用卡账户测试接口自动化练习

本项目基于 Python + pytest + requests，用于练习接口自动化测试。

## 覆盖场景
- 正常获取账户信息（状态码 200）
- 查询不存在的账户信息（状态码 404）

## 技术点
- 使用 `pytest.mark.parametrize` 实现数据驱动测试。
## AI 辅助测试
- 使用 Python + OpenAI SDK 调用 DeepSeek 大模型 API，辅助生成业务测试用例。
## AI 大模型评测
- 使用 DeepEval 框架对大模型的输出进行“幻觉（Hallucination）”评估。
- 构建了基于金融知识库（Context）的测试用例，通过 LLM-as-a-Judge 自动打分，识别模型回答是否与事实相悖。
- 使用 Python 调用大模型，验证 Agent 工具调用意图及异常兜底策略。

