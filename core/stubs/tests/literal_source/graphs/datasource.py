from datetime import date

from graphs.models.edge import Edge
from graphs.models.graph import Graph
from graphs.models.node import Node
from graphs.plugin_interfaces.data_source_interface import DataSourceInterface


class LiteralSource(DataSourceInterface):
	"""Return a small, deterministic graph for exercising the visualizer."""

	def get_graph(self, name: str = "showcase") -> Graph:
		graph = Graph(name)

		nodes = [
			Node("A", name="Ada", age=36, active=True, score=9.5, joined=date(2020, 1, 15)),
			Node("B", name="Grace", age=40, active=True, score=8.75),
			Node("C", name="Linus", age=28, active=False, score=7.0),
			Node("D", name="Margaret", age=32, active=True, score=9.0),
			Node("E", name="Isolated", active=False),
		]

		for node in nodes:
			graph.add_node(node)

		node_by_id = {node.node_id: node for node in nodes}
		edges = [
			Edge("A-B", node_by_id["A"], node_by_id["B"], weight=2, relation="colleague"),
			Edge("B-C", node_by_id["B"], node_by_id["C"], directed=True, weight=3),
			Edge("C-A", node_by_id["C"], node_by_id["A"], directed=True, relation="cycle"),
			Edge("A-B-directed", node_by_id["A"], node_by_id["B"], directed=True),
			Edge("C-D", node_by_id["C"], node_by_id["D"], weight=1),
			Edge("D-loop", node_by_id["D"], node_by_id["D"], directed=True, relation="self-loop"),
		]

		for edge in edges:
			graph.add_edge(edge)

		return graph

	def get_unique_name(self) -> str:
		return "Literal Source"
