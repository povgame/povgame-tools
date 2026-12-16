# povgame-tools：图像 / 文档算力（Pillow），无状态
# 只给一个健康检查，业务路由自己写。
from fastapi import FastAPI

app = FastAPI(title="povgame-tools")


@app.get("/healthz")
def healthz():
    return {"code": 0, "message": "ok", "data": {"service": "povgame-tools"}}
