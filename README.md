# [Povgame Tools](https://github.com/povgame/povgame-tools)
基于 Python 3.12 + FastAPI + Pillow 开发的 povgame 算力服务（:8084），做图像 / 文档处理，无状态。

```bash
python3.12 -m venv .venv          # 一律用 .venv 管理依赖
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8084
```

- 健康检查：`GET /healthz`；接口文档：`http://127.0.0.1:8084/docs`

骨架只到「能启动」。

## 许可证

本项目采用 [Business Source License 1.1（BSL 1.1）](LICENSE)，具体条款请参阅 [LICENSE 文件](LICENSE)。
