from typing import List, Union
from importlib.metadata import entry_points

from api.graphs.models.graph import Graph
from api.graphs.plugin_interfaces.data_source_interface import DataSourceInterface
from api.graphs.plugin_interfaces.visualizer_interface import VisualizerInterface

def load_plugins(oznaka):
    plugins = []
    for ep in entry_points(group=oznaka):
        p = ep.load()
        print(f"{ep.name} {p}")
        plugin = p()
        plugins.append(plugin)
    return plugins

def console_menu(**kwargs):
    plugini: List[Union[
        VisualizerInterface,
        DataSourceInterface
    ]] = kwargs.get("data_sources", []) + kwargs.get("visualizers", [])
    if not plugini:
        print("Nije prepoznat nijedan plugin!")
        return

    graph: Graph = Graph("nebitan")
    while True:
        print("-------------------")
        print("Izaberite broj opcije:")
        for i, plugin in enumerate(plugini):
            print(f"{i} {plugin.get_unique_name()}")
        print(f"{len(plugini)} za izlaz")
        try:
            izbor = int(input("Unesite redni broj opcije: "))
        except:
            greska = True
            continue
        if izbor == len(plugini):
            return
        elif 0 <= izbor < len(plugini):
            plugin: Union[VisualizerInterface, DataSourceInterface] = plugini[izbor]
            if isinstance(plugin, DataSourceInterface):
                graph = plugin.get_graph()
            if isinstance(plugin, VisualizerInterface):
                print("-------------------")
                print(plugin.to_visual_form(graph))
        else:
            greska = True


def main():
    data_sources = load_plugins("graphs.data_source")
    visualizers = load_plugins("graphs.visualizer")

    console_menu(data_sources=data_sources,
                 visualizers=visualizers)


if __name__ == "__main__":
    main()