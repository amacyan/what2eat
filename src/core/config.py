
from functools import lru_cache
from typing import Literal

from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    应用配置（支持 PostgreSQL 和 SQLLite，含连接池设置）
    """

    app_name: str = "What to Eat"
    debug: bool = False

    # 数据库配置
    db_type: Literal["postgresql", "sqlite"] = "sqlite"  # 数据库类型，支持 PostgreSQL 和 SQLite

    # PostgreSQL 配置
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = "postgres"
    db_name: str = "what2eat"

    # 连接池配置（仅在使用 PostgreSQL 时生效）
    pool_size: int = 20         # 连接池大小（最大连接数）
    max_overflow: int = 10      # 最大溢出连接数（超过 pool_size 的连接数）
    pool_timeout: int = 30      # 连接池超时时间（秒）
    pool_pre_ping: bool = True  # 是否启用连接池的预检测功能

    # --- 可选调优参数 ---
    pool_recycle: int = 3600    # 连接池回收时间（秒），防止数据库连接超时
    pool_use_lifo: bool = False  # 是否使用 LIFO（后进先出）策略管理连接池
    echo: bool = False           # 是否启用 SQLAlchemy 的 SQL 语句日志输出，便于调试

    # SQLite 配置
    sqlite_db_path: str = "./data/what2eat.sqlite3"

    # @computed_field 的意义是让“算出来的属性”在序列化时和普通字段平起平坐——方便调试、导出、返回 JSON；代价是它也会被 dump 出去，敏感字段要自己把控。
    @computed_field
    @property
    def database_url(self) -> str:
        """
        根据配置生成数据库连接 URL
        """
        if self.db_type == "postgresql":
            return (
                f"postgresql+asyncpg://{self.db_user}:{self.db_password}"
                f"@{self.db_host}:{self.db_port}/{self.db_name}"
            )
        elif self.db_type == "sqlite":
            return f"sqlite+aiosqlite:///{self.sqlite_db_path}"
        else:
            raise ValueError(f"Unsupported db_type: {self.db_type}")

    @computed_field
    @property
    def engine_options(self) -> dict:
        """统一封装 engine options, 方便 create_async_engine 直接使用"""
        if self.db_type == "postgresql":
            return {
                "pool_size": self.pool_size,
                "max_overflow": self.max_overflow,
                "pool_timeout": self.pool_timeout,
                "pool_pre_ping": self.pool_pre_ping,
                "pool_recycle": self.pool_recycle,
                "pool_use_lifo": self.pool_use_lifo,
                "echo": self.echo,
            }
        # SQLite 不需要连接池配置，返回最小参数
        return {"echo": self.echo}

    jwt_secret_key: str = "your-secret-key"  # JWT 密钥，用于签名和验证 JWT

    model_config = SettingsConfigDict(
        env_file=".env",  # 指定环境变量文件路径
        env_file_encoding="utf-8",  # 指定环境变量文件的编码
        case_sensitive=False,   # 环境变量是否区分大小写
    )
# lru_cache 装饰器用于缓存函数的返回值，避免重复创建 Settings 实例，提高性能。在单例的时候实际用不上，因为没有在请求中反复调用 get_settings()，但在测试中可能会被多次调用，所以加上缓存。
@lru_cache()
def get_settings() -> Settings:
    return Settings()  

settings = get_settings()  # 全局单例配置对象，避免重复创建