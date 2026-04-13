import asyncio
import sys
import os

# This line tells Python to look "up" one level to find the 'src' folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Now we import using the full path from the root
try:
    from src.services.processor import DataProcessor, AnalyticsStrategy
    print("✅ Successfully imported modules from src")
except ImportError as e:
    print(f"❌ Still can't find modules. Error: {e}")
    sys.exit(1)

async def test_logic():
    print("🧪 Running Unit Test...")
    processor = DataProcessor(AnalyticsStrategy())
    data = {"id": "test_1", "value": 100}
    
    result = await processor.run(data)
    
    assert result["processed"] is True
    assert "score" in result
    print("✅ Unit Test Passed: Strategy Logic is correct.")

if __name__ == "__main__":
    asyncio.run(test_logic())