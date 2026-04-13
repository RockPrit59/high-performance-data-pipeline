# database.py

class MockDatabase:
    def __init__(self):
        self.storage = {}
    
    async def save(self, key, value):
        """Simulates saving data to a database or cache"""
        self.storage[key] = value
        return True

# Export 'db' as an instance of MockDatabase 
# so main.py can call db.save() directly
db = MockDatabase()