from abc import ABC, abstractmethod

class StorageBackend(ABC):

    @abstractmethod
    async def save(self, file, storage_key: str):
        pass

    @abstractmethod
    async def delete(self, storage_key: str):
        pass

    @abstractmethod
    async def get(self, storage_key: str):
        pass