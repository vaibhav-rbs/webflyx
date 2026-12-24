from abc import ABC, abstractmethod
import json
import os
import pickle


class DataLoadMethod(ABC):
    @abstractmethod
    def load(self, resource: str) -> dict:
        pass

class LocalDataLoader(DataLoadMethod):
    def load(self, resource: str) -> dict:
        dirname = os.path.dirname(__file__)
        filename = os.path.join(dirname, '../../', resource)
        with open(resource, 'r') as f:
            content = f.read()
        return content

class LocalDataLoaderBinary(DataLoadMethod):
    def load(self, resource: str) -> dict:
        dirname = os.path.dirname(__file__)
        filename = os.path.join(dirname, '../../', resource)
        with open(resource, 'rb') as f:
            content = pickle.load(f)
        return content


class DataLoaderService:
    def __init__(self, loader_method: DataLoadMethod):
        self.dataload_method = loader_method

    def load(self, resource: str) -> dict:
        return self.dataload_method.load(resource)


