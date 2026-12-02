from datetime import date

from typing import Dict

from graphs.models.edge import Edge
from graphs.models.graph import Graph
from graphs.models.node import Node
from graphs.plugin_interfaces.data_source_interface import DataSourceInterface
from graphs.type_manager import TypeManager, SupportedValue

class FileSource(DataSourceInterface):

	def get_graph(self, name: str = "showcase") -> Graph:
		graph = Graph(name)
		with open("graph.txt", "r") as f:
			for line in f.readlines():
				attrs: Dict[str, str] = dict(map(lambda attr: attr.strip().split('='), line[5:].split(',')))
				if 'id' not in attrs:
					raise AttributeError("Object has no attribute 'id'")
				id = attrs.pop('id')
				if line.startswith("node"):
					node: Node = Node(id, **attrs)
					graph.add_node(node)
				elif line.startswith("edge"):
					if 'source' not in attrs:
						raise AttributeError("Object has no attribute 'source'")
					if 'destination' not in attrs:
						raise AttributeError("Object has no attribute 'destination'")

					source_id = attrs.pop('source')
					destination_id = attrs.pop('destination')
					directed = False
					if ('directed' in attrs):
						directed = (attrs.pop('directed').strip().lower() == 'true')
					
					edge: Edge = Edge(id, graph.get_node(source_id), graph.get_node(destination_id), directed=directed, **attrs)
					graph.add_edge(edge)

		return graph

	def get_unique_name(self) -> str:
		return "File Source"
