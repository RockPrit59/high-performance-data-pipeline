from abc import ABC, abstractmethod
import asyncio

# The Strategy Interface
class ProcessingStrategy(ABC):
    @abstractmethod
    async def execute(self, data: dict): pass

# A concrete strategy for high-speed analytics
class AnalyticsStrategy(ProcessingStrategy):
    async def execute(self, data: dict):
        # Simulate a database write or heavy calculation
        await asyncio.sleep(0.01) 
        return {**data, "processed": True, "score": 100}

class DataProcessor:
    def __init__(self, strategy: ProcessingStrategy):
        self.strategy = strategy

    async def run(self, data: dict):
        return await self.strategy.execute(data)