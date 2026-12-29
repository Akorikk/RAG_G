from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    # Models
    gemini_api_key: str = ''
    gemini_chat_model: str = 'gemini-3.5-flash-lite'
    gemini_embed_model: str = 'gemini-embedding-2'
    embed_dim: int = 1024
    groq_api_key: str = ''
    groq_model: str = 'openai/gpt-oss-20b'

    # File storage (Supabase, S3-compatible)
    s3_endpoint_url: str = ''
    s3_region: str = ''
    s3_access_key_id: str = ''
    s3_secret_access_key: str = ''
    s3_bucket: str = ''
    max_upload_bytes: int = 10485760

    # Database (Supabase PostgreSQL)
    database_url: str = ''

    # Vector database
    pinecone_api_key: str = ''
    pinecone_index_name: str = 'atlas-free-index'
    pinecone_cloud: str = 'aws'
    pinecone_region: str = 'us-east-1'
    pinecone_ready_timeout: int = 180

    # App
    min_relevance: float = 0.25
    hitl_enabled: bool = True
    memory_turns: int = 6


@lru_cache
def settings() -> Settings:
    return Settings()