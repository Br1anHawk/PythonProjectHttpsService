from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random
from datetime import datetime

app = FastAPI()

# Разрешаем запросы с React (http://localhost:3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Простой endpoint, возвращающий случайное число
@app.get("/api/number")
def get_random_number():
    return {
        "value": random.randint(1, 100),
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }

# Для проверки, что сервер работает
@app.get("/")
def root():
    return {"message": "FastAPI сервер работает!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)