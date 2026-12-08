import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com" 

# 核心技巧 1：使用 fixture 管理“登录态”
@pytest.fixture(scope="session")
def auth_session():
    session = requests.Session()
    print("\n[Setup] 正在执行登录操作，获取 Token...")
    
    # 模拟登录返回的 Token 和用户ID
    mock_login_response = {"user_id": 1, "token": "fake-jwt-token-abc-123"}
    
    # 核心：把 Token 塞进 Session 的请求头
    session.headers.update({
        "Authorization": f"Bearer {mock_login_response['token']}",
        "Content-Type": "application/json"
    })
    
    # 把用户 ID 挂载到 session 上，供后续用例调用
    session.user_id = mock_login_response["user_id"]
    
    yield session
    print("\n[Teardown] 测试结束，清理操作...")
    session.close()

# 测试用例 1：依赖登录态查询
def test_get_user_info_with_token(auth_session):
    url = f"{BASE_URL}/users/{auth_session.user_id}"
    response = auth_session.get(url)
    
    assert response.status_code == 200
    assert response.json()["username"] == "Bret"
    print("✅ 测试通过：成功带 Token 请求用户信息")

# 测试用例 2：参数关联
def test_query_posts_by_user(auth_session):
    url = f"{BASE_URL}/posts?userId={auth_session.user_id}"
    response = auth_session.get(url)
    assert response.status_code == 200
    
    posts = response.json()
    first_post_id = posts[0]["id"]
    print(f"✅ 获取到第一条帖子 ID: {first_post_id}")
    
    # 利用动态提取的 ID 发起二次请求
    delete_url = f"{BASE_URL}/posts/{first_post_id}"
    delete_response = auth_session.delete(delete_url)
    assert delete_response.status_code == 200
    print(f"✅ 测试通过：成功利用动态提取的 ID 发起二次请求")