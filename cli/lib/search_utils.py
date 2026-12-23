from abc import ABC, abstractmethod
import json
import os


class DataLoadMethod(ABC):
    @abstractmethod
    def load(self, amount: float) -> dict:
        pass


class LocalDataLoader(DataLoadMethod):
    def load(self, resource: str) -> dict:
        dirname = os.path.dirname(__file__)
        filename = os.path.join(dirname, '../../', resource)
        with open(resource, 'r') as f:
            MovieDetails = f.read()
    
        return json.loads(MovieDetails)



class DataLoaderService:
    def __init__(self, loader_method: DataLoadMethod):
        self.dataload_method = loader_method

    def load(self, resource: str) -> dict:
        return self.dataload_method.load(resource)


