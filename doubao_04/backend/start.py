import uvicorn
from app.main import app

if __name__ == "__main__":
    print("启动SMS Platform Backend...")
    print("API地址: http://localhost:8004")
    print("Swagger UI: http://localhost:8004/docs")
    print("ReDoc: http://localhost:8004/redoc")
    print("按 Ctrl+C 停止服务器")
    print()
    
    uvicorn.run(app, host="0.0.0.0", port=8004)
