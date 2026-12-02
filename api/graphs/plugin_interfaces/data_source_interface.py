from abc import ABC, abstractmethod
from ..models.graph import Graph

class DataSourceInterface(ABC):
    """
    @param name an optional string used to specify the graph to get
    """
    @abstractmethod
    def get_graph(self, name: str) -> Graph:
        pass

    @abstractmethod
    def get_unique_name(self) -> str:
        #Should return a unique name for the plugin
        pass