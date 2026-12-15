# synchronous test 
from fastapi import FastAPI
from fastapi.testclient import TestClient

demo_app = FastAPI()

@demo_app.get("/demo")
def read_demo():
    return {"message": "Hello, Demo!"}

client = TestClient(demo_app)

def test_read_demo():
    response = client.get("/demo")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Demo!"} 
