from pydantic import BaseModel


class AppConfig(BaseModel):
    app_name: str = "Championship Market Tool API"
    environment: str = "development"
    database_url: str = "sqlite:///./championship_market_tool.db"
