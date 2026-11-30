import requests

def test_get_account_info():
    url = "https://jsonplaceholder.typicode.com/users/1"
    response = requests.get(url)
    print("\nUser Info:", response.json())
    
    # Check status code and username
    assert response.status_code == 200
    assert response.json()["username"] == "Bret"


def test_get_invalid_user():
    # Test a non-existent user, expected 404
    url = "https://jsonplaceholder.typicode.com/users/99999"
    response = requests.get(url)
    print("\nInvalid User Status Code:", response.status_code)
    
    assert response.status_code == 404