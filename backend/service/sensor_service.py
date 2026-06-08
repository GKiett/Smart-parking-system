import service.adafruit_service as ada

gateway = ada.adafruit

class SensorService:
    def __init__(self):
        pass

    async def getLastTemp(self):
        data = await gateway.getData("dadncambiennhietdo")
        return data[0]["value"]
    
    async def getLastHumid(self):
        data = await gateway.getData("dadncambiendoam")
        return data[0]["value"]
    
    async def getLastBright(self):
        data = await gateway.getData("dadncambienanhsang")
        return data[0]["value"]
    
sensor_service = SensorService()