from fastapi import FastAPI, Response, Depends

from src.core.config import get_settings, Settings

app = FastAPI(description="FastAPI 实战练习项目")

#路由引入
@app.get("/")
def read_root(
    # 使用FastAPI的依赖注入功能获取配置对象
    # FastAPI会自动调用get_settings函数，并将返回的Settings对象传递给setting参数
    # 这里传入的是get_settings函数，而不是Settings类本身，这样可以确保每次请求都会获取最新的配置
    setting: Settings = Depends(get_settings)
):
    """
    一个示例端点，演示如何访问配置
    """
    return {
        "message": f"Hello from the {setting.app_name}!",
        "database_url": setting.database_url,
        "jwt_secret_key": setting.jwt_secret_key,
    }

@app.get("/health")
async def health_check(response: Response):
    """
    健康检查端点，返回200状态码表示服务正常
    """
    response.status_code = 200
    return {"status": "healthy"}