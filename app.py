
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PathFinder AI | BFS Navigation",
    page_icon="🧭",
    layout="wide"
)

# ==========================================
# PREMIUM WHITE THEME
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F7F8FC;
    color: #172033;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

.hero {
    background: linear-gradient(120deg, #14213D, #303F83, #6554C0);
    padding: 36px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 12px 35px rgba(30, 40, 100, 0.15);
}

.hero h1 {
    color: white !important;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #E5E9FF !important;
    font-size: 15px;
}

.section-title {
    font-size: 24px;
    font-weight: 800;
    color: #172554;
    margin-top: 15px;
    margin-bottom: 8px;
}

.info-card {
    background: white;
    border: 1px solid #E6EAF2;
    padding: 22px;
    border-radius: 16px;
    height: 100%;
    box-shadow: 0 5px 18px rgba(20, 30, 60, 0.04);
}

.info-card h3 {
    color: #303F83;
    font-size: 18px;
}

.info-card p {
    color: #5B6475;
    line-height: 1.7;
}

.result-card {
    background: linear-gradient(120deg, #E9F7F0, #F0F8FF);
    border: 1px solid #C9E9D7;
    padding: 24px;
    border-radius: 16px;
    margin-top: 15px;
}

.result-route {
    font-size: 20px;
    font-weight: 800;
    color: #176B48;
    text-align: center;
    line-height: 1.8;
}

.stButton > button {
    background: linear-gradient(110deg, #303F83, #6554C0);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #172554;
    color: white;
    border: none;
}

div[data-baseweb="select"] > div {
    border-radius: 10px;
    border-color: #D9DFEC;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 16px;
    border: 1px solid #E6EAF2;
    border-radius: 13px;
}

.footer {
    text-align: center;
    color: #7B8495;
    font-size: 12px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🧭 PathFinder AI</h1>
    <p>Smart Route Discovery System powered by
    Breadth First Search (BFS)</p>
    <p>Explore locations • Discover connections • Find the shortest path</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# PROJECT INFORMATION
# ==========================================

st.markdown('<div class="section-title">About the Project</div>',
            unsafe_allow_html=True)

st.write("""
PathFinder AI is an interactive route-finding application
developed using Python and Streamlit. It represents a
network of locations as a graph and uses the Breadth First
Search algorithm to find a path with the minimum number
of connections between two selected locations.

BFS explores neighbouring locations level by level.
It is suitable for finding shortest paths in unweighted graphs.
""")

# Information cards
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="info-card">
        <h3>🧠 AI Concept</h3>
        <p>Graph Search and Breadth First Search algorithm
        for intelligent route discovery.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="info-card">
        <h3>⚙️ Technology</h3>
        <p>Python, Streamlit, NetworkX and Matplotlib
        for interactive graph visualization.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="info-card">
        <h3>🎯 Main Objective</h3>
        <p>Find a route between two locations with the
        minimum number of connections.</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# GRAPH WITH 10 LOCATIONS
# ==========================================

graph = {
    "College": ["Bus Stand", "Market"],
    "Bus Stand": ["College", "Railway Station", "Hospital"],
    "Market": ["College", "Hospital", "Shopping Mall"],
    "Railway Station": ["Bus Stand", "Airport"],
    "Hospital": ["Bus Stand", "Market", "Airport", "City Center",
                 "Police Station"],
    "Airport": ["Railway Station", "Hospital", "Stadium"],
    "City Center": ["Hospital", "Shopping Mall"],
    "Shopping Mall": ["Market", "City Center"],
    "Police Station": ["Hospital", "Stadium"],
    "Stadium": ["Police Station", "Airport"]
}

locations = list(graph.keys())


# ==========================================
# BFS ALGORITHM
# ==========================================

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


# ==========================================
# NETWORK GRAPH
# ==========================================

G = nx.Graph()

for location, neighbours in graph.items():
    for neighbour in neighbours:
        G.add_edge(location, neighbour)


# ==========================================
# COMPLETE ROUTE NETWORK DIAGRAM
# ==========================================

st.markdown("---")
st.markdown('<div class="section-title">01 | Location Network</div>',
            unsafe_allow_html=True)

st.write("Explore the complete network of 10 connected locations.")

# Fixed positions for a clean, balanced diagram
positions = {
    "College": (0, 2),
    "Bus Stand": (2, 3),
    "Market": (2, 1),
    "Railway Station": (4, 3),
    "Hospital": (4, 1),
    "Airport": (6, 3),
    "City Center": (6, 1),
    "Shopping Mall": (8, 1),
    "Police Station": (8, 3),
    "Stadium": (10, 2)
}

fig, ax = plt.subplots(figsize=(10, 3.7))

fig.patch.set_facecolor("#F7F8FC")
ax.set_facecolor("#F7F8FC")

nx.draw_networkx_edges(
    G,
    positions,
    ax=ax,
    edge_color="#A7B2C8",
    width=1.8,
    alpha=0.9
)

nx.draw_networkx_nodes(
    G,
    positions,
    ax=ax,
    node_color="#E6EAFE",
    edgecolors="#5263B8",
    linewidths=1.8,
    node_size=1750
)

nx.draw_networkx_labels(
    G,
    positions,
    ax=ax,
    font_size=8,
    font_weight="bold",
    font_color="#26345B"
)

ax.axis("off")
plt.tight_layout()

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.caption("10 locations connected through a graph network.")

# Location count
st.metric("Total Locations in Network", len(locations))


# ==========================================
# FIND BEST ROUTE
# ==========================================

st.markdown("---")

st.markdown('<div class="section-title">02 | Find Your Best Route</div>',
            unsafe_allow_html=True)

st.write("""
Choose your starting location and destination.
The BFS algorithm will calculate a route with the
minimum number of connections.
""")

left, right = st.columns(2)

with left:
    start = st.selectbox(
        "📍 Starting Location",
        locations,
        index=locations.index("College")
    )

with right:
    destination = st.selectbox(
        "🏁 Destination",
        locations,
        index=locations.index("Airport")
    )

find_button = st.button(
    "🔍  FIND BEST ROUTE",
    use_container_width=True
)


# ==========================================
# DISPLAY ROUTE RESULT
# ==========================================

if find_button:

    path, traversal = bfs_shortest_path(
        graph, start, destination
    )

    if path:

        st.success("Your route has been successfully calculated!")

        st.markdown("""
        <div class="section-title">Your Shortest Route</div>
        """, unsafe_allow_html=True)

        route_string = "  →  ".join(path)

        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-route">{route_string}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Result metrics
        m1, m2, m3 = st.columns(3)

        with m1:
            st.metric("Locations", len(path))

        with m2:
            st.metric("Connections", len(path) - 1)

        with m3:
            st.metric("Algorithm", "BFS")

        # Selected route graph
        st.markdown("### Selected Route Visualization")

        if len(path) == 1:
            st.info("Your starting location and destination are the same.")

        else:
            route_graph = nx.Graph()

            route_graph.add_edges_from(
                [(path[i], path[i + 1])
                 for i in range(len(path) - 1)]
            )

            route_positions = {
                node: (i * 2, 0) for i, node in enumerate(path)
            }

            fig2, ax2 = plt.subplots(
                figsize=(min(11, max(4, len(path) * 1.5)), 2.3)
            )

            fig2.patch.set_facecolor("#F7F8FC")
            ax2.set_facecolor("#F7F8FC")

            nx.draw_networkx(
                route_graph,
                route_positions,
                ax=ax2,
                with_labels=True,
                node_color="#D8F5E5",
                edgecolors="#16845B",
                linewidths=2,
                node_size=1900,
                font_size=8,
                font_weight="bold",
                font_color="#176B48",
                edge_color="#16845B",
                width=2.5
            )

            ax2.axis("off")
            plt.tight_layout()

            st.pyplot(fig2, use_container_width=True)
            plt.close(fig2)

        # BFS traversal details
        with st.expander("🧠 View BFS Search Process"):

            st.write("Locations explored by BFS:")

            st.write(" → ".join(traversal))

            st.write(
                "BFS uses a queue and explores locations "
                "level by level until the destination is found."
            )

    else:
        st.error("No route found between the selected locations.")


# ==========================================
# HOW BFS WORKS
# ==========================================

st.markdown("---")
st.markdown('<div class="section-title">03 | How BFS Works</div>',
            unsafe_allow_html=True)

st.write("""
1. Start from the selected starting location.
2. Insert the starting location into a queue.
3. Visit its neighbouring locations.
4. Mark visited locations to avoid repetition.
5. Continue exploring level by level.
6. Stop when the destination is found.
7. Display the shortest path in number of connections.
""")

st.info(
    "Time Complexity: O(V + E) | "
    "Space Complexity: O(V), where V is the number "
    "of vertices and E is the number of edges."
)


# ==========================================
# CONCLUSION
# ==========================================

st.markdown("---")
st.markdown('<div class="section-title">04 | Conclusion</div>',
            unsafe_allow_html=True)

st.write("""
The PathFinder AI project demonstrates how graph theory
and Breadth First Search can be applied to route finding.
It provides an interactive way to understand graph
representation, traversal and shortest-path discovery.

The application can be extended with real map data,
distance-based algorithms and live navigation features.
""")

st.markdown("""
<div class="footer">
    PATHFINDER AI | ROUTE FINDING USING BFS<br>
    Developed with Python • Streamlit • NetworkX
</div>
""", unsafe_allow_html=True)
