
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Route Finding Using BFS",
    page_icon="🗺️",
    layout="wide"
)

# White theme styling
st.markdown("""
<style>
.stApp {
    background-color: white;
    color: #222222;
}
h1, h2, h3, p, label {
    color: #222222 !important;
}
.stButton > button {
    background-color: #1976D2;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 25px;
}
.stButton > button:hover {
    background-color: #0D47A1;
    color: white;
}
[data-testid="stSelectbox"] {
    background-color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------

st.title("🗺️ Route Finding Using BFS")
st.write(
    "Find the shortest route between two locations "
    "using the Breadth First Search algorithm."
)

st.divider()

# ---------------- GRAPH STRUCTURE ----------------
# Original route names are kept unchanged.

graph = {
    "College": ["Bus Stand", "Market"],
    "Bus Stand": ["College", "Railway Station", "Hospital"],
    "Market": ["College", "Hospital"],
    "Railway Station": ["Bus Stand", "Airport"],
    "Hospital": ["Bus Stand", "Market", "Airport"],
    "Airport": ["Railway Station", "Hospital"]
}

# ---------------- BFS ALGORITHM ----------------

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


# ---------------- ROUTE DIAGRAM ----------------

st.header("1. Route Structure Diagram")
st.write("The diagram below shows all available locations and their connections.")

G = nx.Graph()

for location, neighbours in graph.items():
    for neighbour in neighbours:
        G.add_edge(location, neighbour)

# Fixed positions for a neat diagram
positions = {
    "College": (0, 2),
    "Bus Stand": (2, 3),
    "Market": (2, 1),
    "Railway Station": (4, 3),
    "Hospital": (4, 1),
    "Airport": (6, 2)
}

fig, ax = plt.subplots(figsize=(12, 5))
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

nx.draw_networkx(
    G,
    positions,
    ax=ax,
    with_labels=True,
    node_color="#DCEEFF",
    node_size=3500,
    font_size=10,
    font_weight="bold",
    font_color="#17365D",
    edge_color="#777777",
    width=2
)

ax.set_title(
    "Route Network Structure",
    fontsize=16,
    color="#222222",
    pad=20
)
ax.axis("off")

st.pyplot(fig)
plt.close(fig)

st.divider()

# ---------------- FIND ROUTE ----------------

st.header("2. Find Best Route")
st.write("Select your starting point and destination.")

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

if st.button("🔍 Find Route", use_container_width=True):

    path, traversal = bfs_shortest_path(
        graph, start, destination
    )

    if path:
        st.success("Route Found Successfully!")

        st.subheader("Best Route")

        route_text = " → ".join(path)
        st.markdown(
            f"<div style='background-color:#E8F5E9;"
            f"padding:18px;border-radius:10px;"
            f"color:#1B5E20;font-size:20px;"
            f"font-weight:bold;text-align:center;'>"
            f"{route_text}</div>",
            unsafe_allow_html=True
        )

        st.metric("Total Locations", len(path))
        st.metric("Total Steps", len(path) - 1)

        st.subheader("Route Diagram")

        route_graph = nx.Graph()
        route_graph.add_edges_from(
            [(path[i], path[i + 1])
             for i in range(len(path) - 1)]
        )

        route_positions = {
            node: (i, 0) for i, node in enumerate(path)
        }

        fig2, ax2 = plt.subplots(figsize=(10, 2.5))
        fig2.patch.set_facecolor("white")
        ax2.set_facecolor("white")

        nx.draw_networkx(
            route_graph,
            route_positions,
            ax=ax2,
            with_labels=True,
            node_color="#C8E6C9",
            node_size=3000,
            font_size=10,
            font_weight="bold",
            edge_color="#2E7D32",
            width=3
        )

        ax2.axis("off")
        st.pyplot(fig2)
        plt.close(fig2)

        with st.expander("View BFS Traversal"):
            st.write(" → ".join(traversal))

    else:
        st.error("No route found between these locations.")

# ---------------- FOOTER ----------------

st.divider()
st.caption(
    "Project: Route Finding Using BFS | "
    "Algorithm: Breadth First Search | "
    "Developed using Python and Streamlit"
)
