import asyncio

async def have_some_sleep(its_sleep_time):
    await asyncio.sleep(its_sleep_time)
    
async def get_something_doing():
    its_sleep_time = 1
    await have_some_sleep(its_sleep_time)
    
asyncio.run(get_something_doing())