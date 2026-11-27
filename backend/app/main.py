from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import seed
from app.routers import api

# 导入即建表/迁移：即便测试用 TestClient(app) 不进 lifespan，接口也有表可查。
seed.初始化库()

app = FastAPI(title="影湾", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.on_event("startup")
def _启动():
    seed.初始化库()


app.include_router(api)
