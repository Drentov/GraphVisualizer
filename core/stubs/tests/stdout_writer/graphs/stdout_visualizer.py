from typing import List, Dict

from graphs.models.graph import Graph
from graphs.models.node import Node
from graphs.models.edge import Edge
from graphs.plugin_interfaces.visualizer_interface import VisualizerInterface

class StdoutVisualizer(VisualizerInterface):
    def draw_node(self, node: Node) -> str:
        dict: Dict = node.to_dict()
        out = f"id: {dict['id']}"

        for key in dict['attributes']:
            out += f", {key}: {dict['attributes'][key]}"

        return out

    def to_visual_form(self, graph: Graph) -> str:
        nodes: List[Node] = graph.get_all_nodes()
        edges: List[Edge] = graph.get_all_edges()

        out = ""
        for node in nodes:
            out += self.draw_node(node) + "\n"
            for edge in edges:
                printed = False
                if not edge.is_directed():
                    other_node = edge.get_other_node(node)
                    if other_node != None:
                        out += f"\t{other_node.node_id}"
                        printed = True
                else:
                    if edge.get_source_node() == node:
                        out += f"\t{edge.get_destination_node().node_id}"
                        printed = True

                if printed:
                    attrs: Dict = edge.get_all_attributes()
                    out += ", id: " + edge.edge_id
                    for key in attrs:
                        out += f", {key}: {attrs[key]}"
                    out += "\n"


        return out

    def get_unique_name(self) -> str:
        return "Stdout Visualizer"