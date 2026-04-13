# High-Performance Data Pipeline

## 🚀 Features
- **Asynchronous Ingestion**: Handles high-traffic bursts using `asyncio.Queue`.
- **Strategy Pattern**: Decoupled processing logic using `ProcessingStrategy`.
- **Background Workers**: Concurrent data processing to maximize CPU usage.
- **Mock Storage**: High-speed in-memory database implementation.

## 🛠️ Setup
1. `python -m venv venv`
2. `.\venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python main.py`