from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "我的免费 API 站点，合法合规运行中！"}

@app.get("/api/hello/{name}")
def say_hello(name: str):
    return {"msg": f"你好，{name}！这是一个免费的 API 响应。"}

