from fastapi import FastAPI
from contextlib import asynccontextmanager
import asyncio
import time
from processor import DataProcessor, AnalyticsStrategy
from database import db

# 1. Lifespan Manager: Modern way to handle startup/shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize the 3 parallel background workers
    for i in range(3):
        asyncio.create_task(worker(f"Worker-{i}"))
    print("🚀 High-Performance System Online: Workers Active")
    yield
    # Shutdown: Add cleanup logic here if needed
    print("🛑 System Shutting Down")

# 2. Initialize App with Lifespan
app = FastAPI(title="High-Perf Pipeline", lifespan=lifespan)

# Shared Queue for asynchronous processing (Buffer)
data_queue = asyncio.Queue(maxsize=1000)

async def worker(name):
    """Consumes data from the queue and processes it using the Strategy pattern"""
    processor = DataProcessor(AnalyticsStrategy())
    while True:
        data = await data_queue.get()
        try:
            # Process using the Strategy Pattern
            result = await processor.run(data)
            # Save to the Mock Database
            await db.save(f"task_{time.time()}", str(result))
            print(f"✅ Worker {name} processed data.")
        except Exception as e:
            print(f"❌ Worker {name} error: {e}")
        finally:
            # Tell the queue the task is done
            data_queue.task_done()

@app.get("/")
async def home():
    """Home route to prevent 'Not Found' errors"""
    return {
        "status": "Online",
        "message": "High-Performance Data Pipeline is Active",
        "documentation": "/docs"
    }

@app.post("/ingest", status_code=202)
async def ingest(payload: dict):
    """High-speed ingestion endpoint"""
    try:
        # Puts data into queue instantly (Non-blocking)
        data_queue.put_nowait(payload)
        return {"status": "accepted", "queue_depth": data_queue.qsize()}
    except asyncio.QueueFull:
        # Backpressure: Tell the sender the system is at capacity
        return {"status": "error", "message": "System Saturated"}, 503

if __name__ == "__main__":
    import uvicorn
    # Using 'asyncio' loop for Windows compatibility
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)