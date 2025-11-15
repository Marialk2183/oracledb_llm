"""
Configuration settings for the application
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings"""
    
    # Database settings
    ORACLE_HOST: str = os.getenv("ORACLE_HOST", "localhost")
    ORACLE_PORT: str = os.getenv("ORACLE_PORT", "1521")
    ORACLE_SERVICE: str = os.getenv("ORACLE_SERVICE", "XE")
    ORACLE_USER: str = os.getenv("ORACLE_USER", "SYSTEM")
    ORACLE_PASSWORD: str = os.getenv("ORACLE_PASSWORD", "")
    
    # LLM Provider settings (Groq or OpenAI)
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4")
    
    @property
    def llm_provider(self) -> str:
        """Determine which LLM provider to use (Groq preferred if available)"""
        if self.GROQ_API_KEY:
            return "groq"
        elif self.OPENAI_API_KEY:
            return "openai"
        return "none"
    
    # Application settings
    MAX_QUERY_LENGTH: int = int(os.getenv("MAX_QUERY_LENGTH", "1000"))
    LOG_QUERIES: bool = os.getenv("LOG_QUERIES", "true").lower() == "true"
    
    @property
    def oracle_dsn(self) -> str:
        """Build Oracle DSN string"""
        return f"{self.ORACLE_HOST}:{self.ORACLE_PORT}/{self.ORACLE_SERVICE}"

settings = Settings()

