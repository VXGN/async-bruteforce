import asyncio, httpx

URL = ""

async def worker(sem, client: httpx.AsyncClient, payload: dict) -> None:
    async with sem:
        r = await client.post(URL, json=payload)
        print(r.status_code)

def load_lists() -> list:
    with open('passwords.txt', 'r') as f:
        password = f.read().splitlines()
    return password

async def main():
    sem = asyncio.Semaphore(50)
    tasks = []

    async with httpx.AsyncClient(timeout=10) as client:
        for i in range(len(load_lists())):
            payload = {
            "username": i, 
            "password": load_lists()[i % len(load_lists())]}
            tasks.append(worker(sem, client, payload))
        await asyncio.gather(*tasks)

asyncio.run(main())