from pydantic_settings import BaseSettings, SettingsConfigDict

class AuthSettings(BaseSettings):
    """
    Auth 配置
    """

    authjwt_secret_key: str = "your-secret-key"  # JWT
    model_config = SettingsConfigDict(
        env_file=".env.auth",  # 指定环境变量文件路径
        env_file_encoding="utf-8",  # 指定环境变量文件的编码
        case_sensitive=False,   # 环境变量是否区分大小写
    )

auth_settings = AuthSettings()  # 全局单例配置对象，避免重复创建