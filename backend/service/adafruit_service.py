import httpx

# remember to delete when push
# KEY = ""
# USERNAME = "quangnguyen1403" 
KEY = ""
USERNAME = "zanissnguyen"
GATEWAY = "https://io.adafruit.com"

class AdafruitService:

    def __init__(self):
        pass

    async def writeData(self, feed, value):
        payload = {
            "value": value
        }

        async with httpx.AsyncClient() as client:
            res = await client.post(
                f"{GATEWAY}/api/v2/{USERNAME}/feeds/{feed}/data",
                json = payload,
                headers = {
                    "X-AIO-Key": KEY,
                    "Content-Type":"application/json"
                }
            )
            res.raise_for_status()
            return res.json()

    async def getData(self, feed, amount = 1): # 1 is lastest
        async with httpx.AsyncClient() as client:
            res = await client.get(
                f"{GATEWAY}/api/v2/{USERNAME}/feeds/{feed}/data?limit={amount}",
                headers = {
                    "X-AIO-Key": KEY
                }
            )
            res.raise_for_status()
            return res.json()
    
adafruit = AdafruitService()