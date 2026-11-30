# 信用卡账户测试接口自动化练习

本项目基于 Python + pytest + requests，用于练习接口自动化测试。

## 覆盖场景
- 正常获取账户信息（状态码 200）
- 查询不存在的账户信息（状态码 404）

## 技术点
- 使用 `pytest.mark.parametrize` 实现数据驱动测试。
## AI 辅助测试
- 使用 Python + OpenAI SDK 调用 DeepSeek 大模型 API，辅助生成业务测试用例。
