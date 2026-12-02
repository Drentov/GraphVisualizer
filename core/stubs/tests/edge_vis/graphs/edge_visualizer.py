from typing import List, Dict

from graphs.models.graph import Graph
from graphs.models.node import Node
from graphs.models.edge import Edge
from graphs.plugin_interfaces.visualizer_interface import VisualizerInterface

class EdgeVisualizer(VisualizerInterface):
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

        for edge in edges:
            node = edge.get_source_node()
            out += self.draw_node(node) + "\n"
            out += "\t|"
            attrs: Dict = edge.get_all_attributes()
            out += ", id: " + edge.edge_id
            for key in attrs:
                out += f", {key}: {attrs[key]}"
            out += "\n"
            out += "\tV\n"
            node = edge.get_destination_node()
            out += self.draw_node(node) + "\n\n"

        return out

    def get_unique_name(self) -> str:
        return "Edge Visualizer"