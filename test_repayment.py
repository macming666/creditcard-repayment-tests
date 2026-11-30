import pytest
from unittest.mock import patch

# 假设这是我们要测试的一个业务函数
def get_weather_from_api():
    import requests
    # 真实情况下这里会发请求，但现在我们用 mock 把它拦截了
    response = requests.get("https://api.vvhan.com/api/weather?city=杭州")
    return response.json()

# 重点：使用 @patch 拦截 requests.get 方法，不让它真正连网！
@patch("requests.get")
def test_get_weather_mock(mock_get):
    # 1. 自己造一个假的返回结果
    mock_get.return_value.json.return_value = {"success": True, "city": "杭州", "temp": "20度"}
    mock_get.return_value.status_code = 200
    
    # 2. 调用业务函数（此时它不会连网，而是拿到了假数据）
    result = get_weather_from_api()
    
    # 3. 断言假数据里的内容
    assert result["success"] is True
    assert result["city"] == "杭州"
    assert mock_get.return_value.status_code == 200