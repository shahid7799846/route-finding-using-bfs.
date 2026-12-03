
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PathFinder | Route Finding Using BFS",
    page_icon="🧭",
    layout="wide"
)

# ==========================================
# 2. PREMIUM THEME
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F7F8FC !important;
    color: #172033 !important;
}

.block-container {
    max-width: 1150px;
    padding-top: 3.5rem;
    padding-bottom: 3rem;
}

/* HEADER */

.hero {
    background: linear-gradient(120deg, #14213D, #303F83, #6554C0);
    padding: 35px;
    border-radius: 20px;
    margin-top: 12px;
    margin-bottom: 30px;
    box-shadow: 0 10px 30px rgba(30, 40, 100, 0.13);
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 36px;
    font-weight: 800;
}

.hero p {
    color: #E5E9FF !important;
    font-size: 15px;
}

/* SECTION HEADINGS */

.section-title {
    font-size: 24px;
    font-weight: 800;
    color: #263777 !important;
    margin-top: 18px;
    margin-bottom: 10px;
}

/* INFORMATION CARDS */

.info-card {
    background: #FFFFFF;
    border: 1px solid #E3E8F2;
    padding: 22px;
    border-radius: 15px;
    min-height: 130px;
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

/* ==========================================
   LOCATION BOXES - STRONG VISIBILITY
========================================== */

/* Main select box */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #EAF0FA !important;
    border: 2px solid #5263B8 !important;
    border-radius: 10px !important;
    min-height: 50px !important;
    box-shadow: none !important;
}

/* All text inside selected location */
div[data-testid="stSelectbox"] div[data-baseweb="select"] span,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input,
div[data-testid="stSelectbox"] div[data-baseweb="select"] div {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    font-weight: 700 !important;
}

/* Dropdown arrow */
div[data-testid="stSelectbox"] svg {
    fill: #303F83 !important;
    color: #303F83 !important;
}

/* Dropdown popup */
div[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

div[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

/* Dropdown options */
div[role="option"] {
    background-color: #FFFFFF !important;
    color: #172554 !important;
    font-weight: 600 !important;
}

/* Option text */
div[role="option"] * {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
}

/* Hover effect */
div[role="option"]:hover {
    background-color: #DCE6FA !important;
}

/* Selected option */
div[aria-selected="true"] {
    background-color: #DCE6FA !important;
    color: #172554 !important;
}

/* FIND ROUTE BUTTON */

.stButton > button {
    background: linear-gradient(110deg, #303F83, #6554C0);
    color: #FFFFFF !important;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #172554;
    color: #FFFFFF !important;
    border: none;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E0E5F0;
    border-radius: 13px;
    padding: 15px;
}

/* ROUTE RESULT */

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
    color: #176B48 !important;
    text-align: center;
    line-height: 1.9;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #7B8495;
    font-size: 12px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. MAIN HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🧭 PathFinder</h1>
    <p>Smart Route Finding System</p>
    <p>Explore locations • Discover connections • Find the shortest path</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 4. BFS THEORY
# ==========================================

st.markdown(
    '<div class="section-title">About Breadth First Search</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <h3>What is BFS?</h3>
    <p>
    Breadth First Search (BFS) is a graph traversal algorithm
    that explores locations level by level. It first visits
    the starting location and then checks all its neighbouring
    locations before moving to the next level.
    </p>
    <p>
    BFS uses a Queue (FIFO) to manage locations and a Visited
    Set to avoid visiting the same location repeatedly.
    In an unweighted graph, BFS finds a path with the minimum
    number of connections.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="info-card">
        <h3>📌 Graph</h3>
        <p>Locations are represented as nodes
        and connections as edges.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="info-card">
        <h3>📥 Queue</h3>
        <p>BFS uses First In, First Out order
        to explore neighbouring locations.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="info-card">
        <h3>✓ Shortest Path</h3>
        <p>Finds the minimum number of connections
        in an unweighted graph.</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 5. TEN LOCATION GRAPH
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
# 6. BFS ALGORITHM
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
# 7. ROUTE STRUCTURE DIAGRAM
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">01 | Route Structure</div>',
    unsafe_allow_html=True
)

st.write(
    "The diagram below displays all 10 locations "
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
    G, positions, ax=ax,
    edge_color="#A7B2C8",
    width=1.8,
    alpha=0.9
)

nx.draw_networkx_nodes(
    G, positions, ax=ax,
    node_color="#E6EAFE",
    edgecolors="#5263B8",
    linewidths=1.8,
    node_size=1750
)

nx.draw_networkx_labels(
    G, positions, ax=ax,
    font_size=8,
    font_weight="bold",
    font_color="#26345B"
)

ax.axis("off")
plt.tight_layout()

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.caption("Complete route network containing 10 locations.")

st.metric("Total Locations", len(locations))


# ==========================================
# 8. FIND BEST ROUTE
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">02 | Find Best Route</div>',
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

        with st.expander("View BFS Search Process"):

            st.write("Locations explored by BFS:")
            st.write(" → ".join(traversal))

            st.write("""
            BFS explores neighbouring locations level by level
            using a queue until it reaches the destination.
            """)

    else:

        st.error("No route found between the selected locations.")


# ==========================================
# 10. WORKING PROCESS
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">03 | Working Process</div>',
    unsafe_allow_html=True
)

st.write("""
1. Select the starting location.
2. Select the destination.
3. The system places the starting location in a queue.
4. BFS visits neighbouring locations level by level.
5. Already visited locations are skipped.
6. The search stops when the destination is found.
7. The shortest route is displayed on the screen.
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
PathFinder demonstrates the working of the Breadth First
Search algorithm through an interactive route network.
It helps users understand graph representation, queue-based
traversal and shortest-path finding in an unweighted graph.
""")

st.markdown("""
<div class="footer">
    PATHFINDER | ROUTE FINDING USING BFS<br>
    Developed using Python • Streamlit • NetworkX
</div>
""", unsafe_allow_html=True)
