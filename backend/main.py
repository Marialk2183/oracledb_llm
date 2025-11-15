"""
FastAPI backend for AI-Powered Oracle SQL & PL/SQL Assistant
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

from backend.config import settings
from backend.database import get_db_connection, init_database
from backend.routers import sql, plsql, schema, logs, suggestions

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database connection on startup"""
    try:
        await init_database()
        yield
    finally:
        pass

app = FastAPI(
    title="AI-Powered Oracle SQL Assistant API",
    description="Backend API for natural language SQL querying and PL/SQL generation",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(sql.router, prefix="/api/sql", tags=["SQL"])
app.include_router(plsql.router, prefix="/api/plsql", tags=["PL/SQL"])
app.include_router(schema.router, prefix="/api/schema", tags=["Schema"])
app.include_router(logs.router, prefix="/api/logs", tags=["Logs"])
app.include_router(suggestions.router, prefix="/api/suggestions", tags=["Suggestions"])

@app.get("/")
async def root():
    return {"message": "AI-Powered Oracle SQL Assistant API", "status": "running"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    import asyncio
    from backend.database import _connection_pool
    
    conn = None
    try:
        conn = await get_db_connection()
        if conn:
            # Test query (run in executor since cursor operations are sync)
            def test_connection(c):
                cursor = c.cursor()
                try:
                    cursor.execute("SELECT 1 FROM DUAL")
                    cursor.fetchone()
                    return True
                finally:
                    cursor.close()
            
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(None, test_connection, conn)
            if result:
                return {"status": "healthy", "database": "connected"}
            else:
                return {"status": "unhealthy", "database": "query_failed"}
        else:
            return {"status": "unhealthy", "database": "disconnected"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}
    finally:
        if conn:
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, _connection_pool.release, conn)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

