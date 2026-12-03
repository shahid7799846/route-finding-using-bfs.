
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Route Finding Using BFS",
    page_icon="🗺️",
    layout="centered"
)

# WHITE THEME
st.markdown("""
<style>
.stApp {
    background-color: #FFFFFF;
    color: #222222;
}
h1, h2, h3, p, label {
    color: #222222 !important;
}
.stButton > button {
    background-color: #1976D2;
    color: white;
    border-radius: 7px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# TITLE
st.title("🗺️ Route Finding Using BFS")
st.write("A simple AI-based route finding application using Python.")

st.divider()

# PROJECT THEORY
st.header("About the Project")

st.write("""
Route Finding Using Breadth First Search (BFS) is a
Python-based application that finds a route between two
locations in a network.

The locations are represented as nodes and the connections
between them are represented as edges.

BFS explores the graph level by level and finds a route
with the minimum number of connections in an unweighted graph.

This application uses Streamlit to provide an interactive
interface where users can select a starting location and
destination to find a route.
""")

st.subheader("Objectives")
st.write("""
- To understand the Breadth First Search algorithm.
- To represent locations using a graph.
- To find a route between two selected locations.
- To display the route in a simple diagram.
""")

st.subheader("Technologies Used")
st.write("""
- Python
- Streamlit
- NetworkX
- Matplotlib
- Breadth First Search (BFS)
""")

st.divider()

# ORIGINAL ROUTE GRAPH - NAMES UNCHANGED
graph = {
    "College": ["Bus Stand", "Market"],
    "Bus Stand": ["College", "Railway Station", "Hospital"],
    "Market": ["College", "Hospital"],
    "Railway Station": ["Bus Stand", "Airport"],
    "Hospital": ["Bus Stand", "Market", "Airport"],
    "Airport": ["Railway Station", "Hospital"]
}

# BFS FUNCTION
def bfs_shortest_path(graph, start, destination):
    queue = deque([[start]])
    visited = {start}
    traversal = []

    while queue:
        path = queue.popleft()
        current = path[-1]
        traversal.append(current)

        if current == destination:
            return path, traversal

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])

    return None, traversal


# SMALL ROUTE STRUCTURE DIAGRAM
st.header("Route Structure")

G = nx.Graph()

for location, neighbours in graph.items():
    for neighbour in neighbours:
        G.add_edge(location, neighbour)

positions = {
    "College": (0, 1),
    "Bus Stand": (1, 2),
    "Market": (1, 0),
    "Railway Station": (2, 2),
    "Hospital": (2, 0),
    "Airport": (3, 1)
}

fig, ax = plt.subplots(figsize=(5, 2.5))
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

nx.draw_networkx(
    G,
    positions,
    ax=ax,
    node_color="#DCEEFF",
    node_size=1100,
    font_size=7,
    font_weight="bold",
    font_color="#17365D",
    edge_color="#888888",
    width=1.5
)

ax.axis("off")
plt.tight_layout()
st.pyplot(fig, use_container_width=False)
plt.close(fig)

st.caption("Diagram showing all original locations and their connections.")

st.divider()

# ROUTE FINDING SECTION
st.header("Find Best Route")
st.write("Choose your starting location and destination.")

locations = list(graph.keys())

col1, col2 = st.columns(2)

with col1:
    start = st.selectbox(
        "Starting Location",
        locations,
        index=locations.index("College")
    )

with col2:
    destination = st.selectbox(
        "Destination",
        locations,
        index=locations.index("Airport")
    )

if st.button("Find Route", use_container_width=True):

    path, traversal = bfs_shortest_path(
        graph, start, destination
    )

    if path:
        st.success("Route Found Successfully!")

        st.subheader("Best Route")
        st.markdown(
            f"""
            <div style="
                background-color:#E8F5E9;
                padding:12px;
                border-radius:8px;
                color:#1B5E20;
                text-align:center;
                font-size:17px;
                font-weight:bold;">
                {" → ".join(path)}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write(f"**Total Locations:** {len(path)}")
        st.write(f"**Total Connections:** {len(path) - 1}")

        st.subheader("Selected Route Diagram")

        if len(path) == 1:
            st.info("Starting location and destination are the same.")
        else:
            route_graph = nx.Graph()
            route_graph.add_edges_from(
                [(path[i], path[i + 1])
                 for i in range(len(path) - 1)]
            )

            route_positions = {
                node: (i, 0) for i, node in enumerate(path)
            }

            fig2, ax2 = plt.subplots(
                figsize=(min(7, max(3, len(path) * 1.3)), 1.5)
            )
            fig2.patch.set_facecolor("white")
            ax2.set_facecolor("white")

            nx.draw_networkx(
                route_graph,
                route_positions,
                ax=ax2,
                node_color="#C8E6C9",
                node_size=1100,
                font_size=8,
                font_weight="bold",
                edge_color="#2E7D32",
                width=2
            )

            ax2.axis("off")
            plt.tight_layout()
            st.pyplot(fig2, use_container_width=False)
            plt.close(fig2)

        with st.expander("View BFS Traversal"):
            st.write(" → ".join(traversal))

    else:
        st.error("No route found.")

st.divider()

# CONCLUSION
st.header("Conclusion")
st.write("""
This project demonstrates how the BFS algorithm can be used
to find a route between locations. It provides a simple and
interactive way to understand graph traversal and shortest
path finding in an unweighted graph.
""")

st.caption("Route Finding Using BFS | Python + Streamlit")
