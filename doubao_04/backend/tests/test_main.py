from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "SMS Platform Backend"}

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_send_sms():
    sms_data = {
        "phone_number": "13800138000",
        "message": "Test SMS message"
    }
    response = client.post("/send-sms", json=sms_data)
    assert response.status_code == 200
    response_data = response.json()
    assert response_data["status"] == "success"
    assert response_data["phone_number"] == sms_data["phone_number"]
    assert response_data["message"] == sms_data["message"]
    assert "message_id" in response_data
