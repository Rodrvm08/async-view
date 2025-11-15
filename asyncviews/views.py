import asyncio
import httpx
import time
from time import sleep
from django.http import HttpResponse

async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)
    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org/")
        print(r)

def http_call_sync():
    for num in range(1, 6):
        sleep(1)
        print(num)
    r = httpx.get("https://httpbin.org/")
    print(r)

async def async_view(request):
    loop = asyncio.get_event_loop()
    loop.create_task(http_call_async())
    return HttpResponse("Non-blocking HTTP request")

def sync_view(request):
    http_call_sync()
    return HttpResponse("Blocking HTTP request")


async def async_timed_view(request):
    start_time = time.time()
    
    await asyncio.sleep(2)  
    async with httpx.AsyncClient() as client:
        response = await client.get("https://httpbin.org/delay/1")
    
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    return HttpResponse(f"Operação assíncrona concluída em {elapsed_time:.2f} segundos. Status: {response.status_code}")