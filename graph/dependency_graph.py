import networkx as nx

class DependencyGraph:
    def __init__(self, tables_metadata: dict):
        self.tables_metadata = tables_metadata
        self.graph = nx.DiGraph()

    def build(self):
        for table in self.tables_metadata:
            self.graph.add_node(table)

        for table, meta in self.tables_metadata.items():
            for fk in meta["foreign_keys"]:
                self.graph.add_edge(fk["ref_table"], table)

        if not nx.is_directed_acyclic_graph(self.graph):
            raise Exception("❌ Cyclic dependency detected between tables")

        return list(nx.topological_sort(self.graph))
