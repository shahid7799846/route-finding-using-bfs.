
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

from bfs_algorithm import bfs_shortest_path

st.set_page_config(
    page_title="Route Finding Using BFS",
    page_icon="🧭",
    layout="wide"
)

# APPLICATION HEADER

st.title("🧭 Route Finding Using BFS")

st.write(
    "Find the shortest route between locations "
    "using Breadth First Search Algorithm."
)

st.divider()

# GRAPH DATA

graph = {
    "College": ["Bus Stand", "Market"],
    "Bus Stand": ["College", "Railway Station", "Hospital"],
    "Market": ["College", "Hospital"],
    "Railway Station": ["Bus Stand", "Airport"],
    "Hospital": ["Bus Stand", "Market", "Airport"],
    "Airport": ["Railway Station", "Hospital"]
}

# USER INPUT

st.sidebar.header("Route Selection")

locations = list(graph.keys())

start = st.sidebar.selectbox(
    "Starting Location",
    locations
)

destination = st.sidebar.selectbox(
    "Destination",
    locations,
    index=5
)

find = st.sidebar.button(
    "Find Shortest Route",
    type="primary"
)

# ROUTE CALCULATION

if find:

    if start == destination:

        path = [start]
        traversal = [start]

    else:

        path, traversal = bfs_shortest_path(
            graph,
            start,
            destination
        )

    st.subheader("Route Result")

    if path:

        st.success("Shortest Route Found!")

        st.markdown(
            "### " + " → ".join(path)
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Steps",
            len(path) - 1
        )

        col2.metric(
            "Total Locations",
            len(path)
        )

        st.write("BFS Traversal Order:")
        st.write(" → ".join(traversal))

        # GRAPH VISUALIZATION

        G = nx.Graph()

        for location, neighbours in graph.items():

            for neighbour in neighbours:
                G.add_edge(location, neighbour)

        fig, ax = plt.subplots(figsize=(9, 6))

        pos = nx.spring_layout(G, seed=42)

        nx.draw_networkx_edges(
            G, pos, ax=ax,
            edge_color="gray"
        )

        route_edges = list(
            zip(path, path[1:])
        )

        nx.draw_networkx_edges(
            G, pos,
            edgelist=route_edges,
            edge_color="green",
            width=4,
            ax=ax
        )

        nx.draw_networkx_nodes(
            G, pos,
            node_color="skyblue",
            node_size=2000,
            ax=ax
        )

        nx.draw_networkx_labels(
            G, pos,
            font_size=9,
            font_weight="bold",
            ax=ax
        )

        ax.axis("off")

        st.pyplot(fig)
        plt.close(fig)

    else:

        st.error("No route found!")

# PROJECT INFORMATION

st.divider()

st.subheader("About This Project")

st.write("""
This application uses the Breadth First Search
algorithm to find the shortest path between
two locations in an unweighted graph.

Features:
- Starting location selection
- Destination selection
- Shortest path calculation
- BFS traversal order
- Graph visualization
""")

st.info(
    "Time Complexity: O(V + E)"
)
