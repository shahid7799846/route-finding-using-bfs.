
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PathFinder AI | Route Finding Using BFS",
    page_icon="🧭",
    layout="wide"
)

# ==========================================
# 2. PREMIUM WHITE THEME
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F7F8FC;
    color: #172033;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label {
    color: #172033;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #14213D, #303F83, #6554C0);
    padding: 35px;
    border-radius: 20px;
    margin-bottom: 25px;
    box-shadow: 0 10px 30px rgba(30, 40, 100, 0.12);
}

.hero h1 {
    color: white !important;
    font-size: 36px;
    font-weight: 800;
}

.hero p {
    color: #E5E9FF !important;
    font-size: 15px;
}

/* Section headings */
.section-title {
    font-size: 24px;
    font-weight: 800;
    color: #263777;
    margin-top: 15px;
    margin-bottom: 10px;
}

/* Information cards */
.info-card {
    background: #FFFFFF;
    border: 1px solid #E3E8F2;
    padding: 20px;
    border-radius: 15px;
    min-height: 145px;
    box-shadow: 0 5px 18px rgba(20, 30, 60, 0.04);
}

.info-card h3 {
    color: #303F83 !important;
    font-size: 18px;
}

.info-card p {
    color: #5B6475 !important;
    line-height: 1.7;
}

/* LOCATION DROPDOWNS */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1.5px solid #5263B8 !important;
    border-radius: 10px !important;
    min-height: 48px !important;
}

div[data-baseweb="select"] input {
    color: #172033 !important;
}

div[data-baseweb="select"] span {
    color: #172033 !important;
    font-weight: 600 !important;
}

div[data-baseweb="select"] svg {
    fill: #303F83 !important;
}

/* Dropdown menu */
div[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

div[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

li[role="option"] {
    background-color: #FFFFFF !important;
    color: #172033 !important;
}

li[role="option"]:hover {
    background-color: #E6EAFE !important;
    color: #172554 !important;
}

/* Find route button */
.stButton > button {
    background: linear-gradient(110deg, #303F83, #6554C0);
    color: #FFFFFF !important;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #172554;
    color: #FFFFFF !important;
    border: none;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E0E5F0;
    border-radius: 13px;
    padding: 15px;
}

/* Result card */
.result-card {
    background: linear-gradient(120deg, #E9F7F0, #F0F8FF);
    border: 1px solid #C9E9D7;
    padding: 22px;
    border-radius: 15px;
    margin-top: 12px;
}

.result-route {
    font-size: 20px;
    font-weight: 800;
    color: #176B48;
    text-align: center;
    line-height: 1.9;
}

/* Footer */
.footer {
    text-align: center;
    color: #7B8495;
    font-size: 12px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🧭 PathFinder AI</h1>
    <p>Smart Route Discovery System Powered by BFS</p>
    <p>Explore locations • Discover connections • Find the shortest path</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 4. PROJECT INTRODUCTION
# ==========================================

st.markdown(
    '<div class="section-title">About the Project</div>',
    unsafe_allow_html=True
)

st.write("""
PathFinder AI is an interactive route-finding application
developed using Python and Streamlit. It represents a
network of locations as a graph and uses the Breadth First
Search algorithm to find a path with the minimum number
of connections between two selected locations.

BFS explores neighbouring locations level by level.
It is suitable for finding shortest paths in unweighted graphs.
""")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="info-card">
        <h3>🧠 AI Concept</h3>
        <p>Graph Search and Breadth First Search
        for intelligent route discovery.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="info-card">
        <h3>⚙️ Technologies</h3>
        <p>Python, Streamlit, NetworkX and
        Matplotlib for graph visualization.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="info-card">
        <h3>🎯 Objectives</h3>
        <p>Represent locations as a graph and find
        routes with minimum connections.</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 5. GRAPH WITH 10 LOCATIONS
# ==========================================

graph = {
    "College": ["Bus Stand", "Market"],
    "Bus Stand": ["College", "Railway Station", "Hospital"],
    "Market": ["College", "Hospital", "Shopping Mall"],
    "Railway Station": ["Bus Stand", "Airport"],
    "Hospital": [
        "Bus Stand", "Market", "Airport",
        "City Center", "Police Station"
    ],
    "Airport": ["Railway Station", "Hospital", "Stadium"],
    "City Center": ["Hospital", "Shopping Mall"],
    "Shopping Mall": ["Market", "City Center"],
    "Police Station": ["Hospital", "Stadium"],
    "Stadium": ["Police Station", "Airport"]
}

locations = list(graph.keys())


# ==========================================
# 6. BREADTH FIRST SEARCH ALGORITHM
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
# 7. COMPLETE NETWORK DIAGRAM
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">01 | Location Network</div>',
    unsafe_allow_html=True
)

st.write(
    "The following diagram represents all 10 locations "
    "and their connections."
)

G = nx.Graph()

for location, neighbours in graph.items():
    for neighbour in neighbours:
        G.add_edge(location, neighbour)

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

st.caption("Complete network containing 10 connected locations.")

st.metric("Total Locations", len(locations))


# ==========================================
# 8. FIND BEST ROUTE
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">02 | Find Your Best Route</div>',
    unsafe_allow_html=True
)

st.write(
    "Select your starting location and destination "
    "to discover the shortest route."
)

left, right = st.columns(2)

with left:
    start = st.selectbox(
        "📍 Starting Location",
        locations,
        index=locations.index("College"),
        key="start_location"
    )

with right:
    destination = st.selectbox(
        "🏁 Destination",
        locations,
        index=locations.index("Airport"),
        key="destination_location"
    )

find_button = st.button(
    "🔍 FIND BEST ROUTE",
    use_container_width=True
)


# ==========================================
# 9. ROUTE RESULTS
# ==========================================

if find_button:

    path, traversal = bfs_shortest_path(
        graph, start, destination
    )

    if path:

        st.success("Route Found Successfully!")

        st.markdown(
            '<div class="section-title">Your Shortest Route</div>',
            unsafe_allow_html=True
        )

        route_string = " → ".join(path)

        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-route">
                    {route_string}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        m1, m2, m3 = st.columns(3)

        with m1:
            st.metric("Total Locations", len(path))

        with m2:
            st.metric("Total Connections", len(path) - 1)

        with m3:
            st.metric("Algorithm", "BFS")

        st.markdown("### Selected Route Diagram")

        if len(path) == 1:

            st.info(
                "Starting location and destination are the same."
            )

        else:

            route_graph = nx.Graph()

            route_graph.add_edges_from(
                [
                    (path[i], path[i + 1])
                    for i in range(len(path) - 1)
                ]
            )

            route_positions = {
                node: (i * 2, 0)
                for i, node in enumerate(path)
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

        with st.expander("🧠 View BFS Search Process"):

            st.write("Locations explored by BFS:")
            st.write(" → ".join(traversal))

            st.write("""
            BFS uses a queue and explores neighbouring
            locations level by level until the destination
            is found.
            """)

    else:

        st.error("No route found between the selected locations.")


# ==========================================
# 10. HOW BFS WORKS
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">03 | How BFS Works</div>',
    unsafe_allow_html=True
)

st.write("""
1. Start from the selected starting location.
2. Insert the starting location into a queue.
3. Visit its neighbouring locations.
4. Mark visited locations to avoid repetition.
5. Continue exploring level by level.
6. Stop when the destination is found.
7. Display the route with the minimum number of connections.
""")

st.info(
    "Time Complexity: O(V + E) | "
    "Space Complexity: O(V), where V is the number "
    "of vertices and E is the number of edges."
)


# ==========================================
# 11. CONCLUSION
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">04 | Conclusion</div>',
    unsafe_allow_html=True
)

st.write("""
This project demonstrates how graph theory and the
Breadth First Search algorithm can be applied to route
finding. It provides an interactive way to understand
graph representation, traversal and shortest-path discovery.

In future, the application can be enhanced using real map
data, distance-based algorithms and live navigation features.
""")

st.markdown("""
<div class="footer">
    PATHFINDER AI | ROUTE FINDING USING BFS<br>
    Developed using Python • Streamlit • NetworkX
</div>
""", unsafe_allow_html=True)
