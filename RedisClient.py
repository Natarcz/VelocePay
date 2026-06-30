from redis.asyncio import Redis
from typing import Any, Optional
import json


class RedisClient:
    def __init__(self,host:str='localhost',port:int=6379,db:int=0,**kwargs:Any) -> None:
        self.connection=Redis(host,port,db,decode_responses=True,**kwargs)

    @classmethod
    def from_url(cls,url:str,**kwargs)->'RedisClient':
        instance = cls.__new__(cls)
        instance.connection=Redis.from_url(url,decode_responses=True,**kwargs)
        return instance

    async def set_value(self,key:str,value:Any,ex:Optional[int]=None)->bool:
        string_value=self._serialize(value)
        return await self.connection.set(key,string_value,ex=ex)

    async def get_value(self,key:str)->Any:
        string_value=await self.connection.get(key)
        return self._deserialize(string_value)

    async def delete_value(self,key:str)->bool:
        result = await self.connection.delete(key)
        return result>0

    @staticmethod
    def _serialize(value:Any) -> str:
        if isinstance(value,str):
            return value
        try:
            return json.dumps(value,ensure_ascii=False)
        except (TypeError, ValueError) as e:
            raise ValueError(f"Ошибка сериализации данных в JSON: {e}")

    @staticmethod
    def _deserialize(value:Optional[str]) -> Any:
        if value is None:
            return None
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value

    async def close(self):
        await self.connection.close()

    async def exists(self,key:str)->bool:
        result = await self.connection.exists(key)
        return result>0



