import asyncio
import httpx
import time

async def send_data(client, i):
    payload = {"sensor_id": i, "value": 25.5}
    await client.post("http://127.0.0.1:8000/ingest", json=payload)

async def run_benchmark():
    async with httpx.AsyncClient() as client:
        start_time = time.perf_counter()
        
        # Create 100 simultaneous requests
        tasks = [send_data(client, i) for i in range(100)]
        await asyncio.gather(*tasks)
        
        end_time = time.perf_counter()
        print(f"✅ Sent 100 requests in {end_time - start_time:.4f} seconds!")

if __name__ == "__main__":
    # Install httpx first: pip install httpx
    asyncio.run(run_benchmark())