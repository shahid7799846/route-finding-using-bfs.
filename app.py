
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PathFinder - BFS Route Finder",
    page_icon="🧭",
    layout="wide"
)

# ==========================================
# COMPLETE LIGHT THEME CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* GLOBAL TEXT */
html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
    color: #172033 !important;
}

.stApp {
    background: #F5F7FC !important;
}

/* FORCE DARK TEXT EVERYWHERE */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp div,
.stApp strong {
    color: #172033;
}

/* MAIN CONTENT */
.block-container {
    max-width: 1150px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* HERO */
.hero {
    background: linear-gradient(120deg, #172554, #303F83, #6554C0);
    padding: 36px;
    border-radius: 20px;
    margin: 12px 0 30px 0;
    box-shadow: 0 10px 30px rgba(30, 40, 100, 0.12);
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero p {
    color: #E8ECFF !important;
    font-size: 15px;
}

/* SECTION TITLES */
.section-title {
    font-size: 24px;
    font-weight: 800;
    color: #263777 !important;
    margin: 20px 0 12px 0;
}

/* INFORMATION CARDS */
.info-card {
    background: #FFFFFF;
    border: 1px solid #DDE4F0;
    padding: 22px;
    border-radius: 15px;
    min-height: 135px;
    box-shadow: 0 5px 18px rgba(20, 30, 60, 0.04);
}

.info-card h3 {
    color: #303F83 !important;
    font-size: 18px;
}

.info-card p {
    color: #4B5568 !important;
    line-height: 1.7;
}

/* ALL STREAMLIT TEXT */
.stMarkdown p,
.stMarkdown li,
.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stCaption,
.stText,
[data-testid="stCaptionContainer"] {
    color: #263247 !important;
}

/* METRIC BOXES */
div[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE3F0 !important;
    border-radius: 14px !important;
    padding: 18px !important;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] label *,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] *,
div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] *,
div[data-testid="stMetricDelta"],
div[data-testid="stMetricDelta"] * {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
}

div[data-testid="stMetricValue"] {
    font-size: 28px !important;
    font-weight: 800 !important;
}

/* SELECTBOX LABEL */
div[data-testid="stSelectbox"] label,
div[data-testid="stSelectbox"] label p,
div[data-testid="stSelectbox"] label span {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    font-weight: 700 !important;
}

/* SELECTED LOCATION BOX */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #EAF0FA !important;
    border: 2px solid #5263B8 !important;
    border-radius: 10px !important;
    min-height: 50px !important;
}

/* SELECTED LOCATION TEXT */
div[data-testid="stSelectbox"] div[data-baseweb="select"] span,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    font-weight: 700 !important;
}

/* DROPDOWN ARROW */
div[data-testid="stSelectbox"] svg {
    color: #303F83 !important;
    fill: #303F83 !important;
}

/* DROPDOWN MENU */
div[data-baseweb="popover"],
div[data-baseweb="menu"] {
    background: #FFFFFF !important;
}

div[role="option"] {
    background: #FFFFFF !important;
    color: #172554 !important;
}

div[role="option"] *,
div[role="option"] span {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
}

div[role="option"]:hover,
div[aria-selected="true"] {
    background: #DCE6FA !important;
}

/* BUTTON */
.stButton > button {
    background: linear-gradient(110deg, #303F83, #6554C0) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 48px !important;
    font-weight: 700 !important;
}

.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
}

/* RESULT BOX */
.result-card {
    background: #E9F7F0 !important;
    border: 1px solid #B9E4CC;
    padding: 22px;
    border-radius: 15px;
    margin-top: 12px;
}

.result-route {
    color: #176B48 !important;
    font-size: 20px;
    font-weight: 800;
    text-align: center;
    line-height: 1.9;
}

/* ALERTS */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #172033 !important;
}

/* EXPANDER */
div[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #DDE4F0 !important;
    border-radius: 12px !important;
}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary span,
div[data-testid="stExpander"] summary p {
    color: #172554 !important;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #68748A !important;
    font-size: 12px;
    padding: 22px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🧭 PathFinder</h1>
    <p>Smart Route Finding System</p>
    <p>Explore locations • Discover connections • Find the shortest path</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# BFS THEORY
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
    that explores locations level by level. It visits the
    starting location and then checks its neighbouring
    locations before moving to the next level.
    </p>
    <p>
    BFS uses a Queue (FIFO) and a Visited Set to avoid
    visiting locations repeatedly. In an unweighted graph,
    BFS finds a path with the minimum number of connections.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="info-card">
        <h3>📌 Graph</h3>
        <p>Locations are nodes and connections are edges.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="info-card">
        <h3>📥 Queue</h3>
        <p>First In, First Out order is used to explore locations.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="info-card">
        <h3>✓ Shortest Path</h3>
        <p>Finds the minimum number of connections.</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# LOCATION GRAPH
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
# TOTAL LOCATIONS
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">01 | Route Structure</div>',
    unsafe_allow_html=True
)

st.write("Explore the network of all 10 connected locations.")

st.metric(
    label="TOTAL LOCATIONS",
    value="10"
)


# ==========================================
# NETWORK DIAGRAM
# ==========================================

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

fig.patch.set_facecolor("#F5F7FC")
ax.set_facecolor("#F5F7FC")

nx.draw_networkx_edges(
    G, positions,
    ax=ax,
    edge_color="#A7B2C8",
    width=1.8
)

nx.draw_networkx_nodes(
    G, positions,
    ax=ax,
    node_color="#E6EAFE",
    edgecolors="#5263B8",
    linewidths=1.8,
    node_size=1750
)

nx.draw_networkx_labels(
    G, positions,
    ax=ax,
    font_size=8,
    font_weight="bold",
    font_color="#26345B"
)

ax.axis("off")
plt.tight_layout()

st.pyplot(fig, use_container_width=True)
plt.close(fig)


# ==========================================
# FIND BEST ROUTE
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">02 | Find Best Route</div>',
    unsafe_allow_html=True
)

st.write("Choose your starting location and destination.")

left, right = st.columns(2)

with left:
    start = st.selectbox(
        "STARTING LOCATION",
        locations,
        index=locations.index("College"),
        key="start_location"
    )

with right:
    destination = st.selectbox(
        "DESTINATION",
        locations,
        index=locations.index("Airport"),
        key="destination_location"
    )

find_button = st.button(
    "🔍 FIND BEST ROUTE",
    use_container_width=True
)


# ==========================================
# ROUTE RESULT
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
            st.metric("TOTAL LOCATIONS", len(path))

        with m2:
            st.metric("TOTAL CONNECTIONS", len(path) - 1)

        with m3:
            st.metric("ALGORITHM", "BFS")

        st.markdown("### Selected Route Diagram")

        if len(path) > 1:

            route_graph = nx.Graph()

            route_graph.add_edges_from([
                (path[i], path[i + 1])
                for i in range(len(path) - 1)
            ])

            route_positions = {
                node: (i * 2, 0)
                for i, node in enumerate(path)
            }

            fig2, ax2 = plt.subplots(
                figsize=(min(11, max(4, len(path) * 1.5)), 2.3)
            )

            fig2.patch.set_facecolor("#F5F7FC")
            ax2.set_facecolor("#F5F7FC")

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

        else:
            st.info("You are already at your destination.")

        with st.expander("VIEW BFS SEARCH PROCESS"):
            st.write("Locations explored by BFS:")
            st.write(" → ".join(traversal))

    else:
        st.error("No route found.")


# ==========================================
# WORKING PROCESS
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">03 | Working Process</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <p><b>Step 1:</b> Select the starting location.</p>
    <p><b>Step 2:</b> Select the destination.</p>
    <p><b>Step 3:</b> The starting location is added to the queue.</p>
    <p><b>Step 4:</b> BFS explores neighbouring locations level by level.</p>
    <p><b>Step 5:</b> Already visited locations are skipped.</p>
    <p><b>Step 6:</b> The search stops when the destination is found.</p>
    <p><b>Step 7:</b> The shortest route is displayed.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="info-card">
    <h3>Algorithm Complexity</h3>
    <p><b>Time Complexity:</b> O(V + E)</p>
    <p><b>Space Complexity:</b> O(V)</p>
    <p>V represents vertices (locations) and E represents edges (connections).</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# CONCLUSION
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">04 | Conclusion</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <p>
    PathFinder demonstrates the Breadth First Search algorithm
    through an interactive route network. It helps users
    understand graph representation, queue-based traversal
    and shortest-path finding in an unweighted graph.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    PATHFINDER | ROUTE FINDING USING BFS<br>
    Developed using Python • Streamlit • NetworkX
</div>
""", unsafe_allow_html=True)
