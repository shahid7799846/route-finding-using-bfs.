
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import time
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
# LIGHT THEME CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
    color: #172033 !important;
}

.stApp {
    background: #F5F7FC !important;
}

.block-container {
    max-width: 1250px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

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

.section-title {
    font-size: 24px;
    font-weight: 800;
    color: #263777 !important;
    margin: 20px 0 12px 0;
}

.info-card {
    background: #FFFFFF;
    border: 1px solid #DDE4F0;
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
    color: #4B5568 !important;
    line-height: 1.7;
}

.stMarkdown p,
.stMarkdown li,
.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3 {
    color: #263247 !important;
}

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
div[data-testid="stMetricLabel"] * {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
}

div[data-testid="stMetricValue"] {
    font-size: 28px !important;
    font-weight: 800 !important;
}

div[data-testid="stSelectbox"] label,
div[data-testid="stSelectbox"] label p,
div[data-testid="stSelectbox"] label span {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    font-weight: 700 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #EAF0FA !important;
    border: 2px solid #5263B8 !important;
    border-radius: 10px !important;
    min-height: 50px !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] span,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input {
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    font-weight: 700 !important;
}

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
    word-wrap: break-word;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #172033 !important;
}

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
# EXACT CONNECTIONS FROM UPLOADED DIAGRAM
# ==========================================

edges = [
    ("College", "Bus Stand"),
    ("College", "Market"),

    ("Bus Stand", "Railway Station"),
    ("Bus Stand", "Hospital"),

    ("Market", "Hospital"),

    ("Railway Station", "Airport"),

    ("Hospital", "Airport"),
    ("Hospital", "City Center"),
    ("Hospital", "Police Station"),

    ("City Center", "Shopping Mall"),

    ("Airport", "Stadium"),

    ("Police Station", "Stadium")
]

G = nx.Graph()
G.add_edges_from(edges)

locations = [
    "College",
    "Bus Stand",
    "Market",
    "Railway Station",
    "Hospital",
    "Airport",
    "City Center",
    "Shopping Mall",
    "Police Station",
    "Stadium"
]

# Neighbour order follows the connections above
graph = {
    location: list(G.neighbors(location))
    for location in locations
}


# ==========================================
# ORIGINAL DIAGRAM POSITIONS
# ==========================================

positions = {
    "College": (0, 2),
    "Bus Stand": (2, 3.5),
    "Market": (2, 0.5),
    "Railway Station": (4, 3.5),
    "Hospital": (4, 0.5),
    "Airport": (6, 3.5),
    "City Center": (6, 0.5),
    "Shopping Mall": (8, 0.5),
    "Police Station": (8, 3.5),
    "Stadium": (10, 2)
}


# ==========================================
# NETWORK DRAWING FUNCTION
# ==========================================

def draw_network(
    explored=None,
    discovered=None,
    current=None,
    start=None,
    destination=None,
    final_path=None,
    title="PATHFINDER NETWORK"
):

    explored = set(explored or [])
    discovered = set(discovered or [])
    final_path = final_path or []

    fig, ax = plt.subplots(figsize=(13, 4.8))

    fig.patch.set_facecolor("#F5F7FC")
    ax.set_facecolor("#F5F7FC")

    # Identify final path connections

    path_edges = {
        frozenset((final_path[i], final_path[i + 1]))
        for i in range(len(final_path) - 1)
    }

    # Draw network edges

    for u, v in G.edges():

        if frozenset((u, v)) in path_edges:
            color = "#15945B"
            width = 4.5
        else:
            color = "#A7B2C8"
            width = 2

        nx.draw_networkx_edges(
            G,
            positions,
            edgelist=[(u, v)],
            ax=ax,
            edge_color=color,
            width=width
        )

    # Node colours

    node_colors = []

    for node in G.nodes():

        if final_path and node in final_path:
            color = "#B9F2D2"

        elif node == current:
            color = "#FFD166"

        elif node == destination:
            color = "#FFB8B8"

        elif node == start:
            color = "#A7E8C5"

        elif node in explored:
            color = "#C8D9FF"

        elif node in discovered:
            color = "#DCE6FA"

        else:
            color = "#E6EAFE"

        node_colors.append(color)

    nx.draw_networkx_nodes(
        G,
        positions,
        ax=ax,
        node_color=node_colors,
        edgecolors="#5263B8",
        linewidths=2,
        node_size=1900
    )

    # Location labels

    nx.draw_networkx_labels(
        G,
        positions,
        ax=ax,
        font_size=9,
        font_weight="bold",
        font_color="#26345B"
    )

    ax.set_title(
        title,
        fontsize=13,
        fontweight="bold",
        color="#303F83",
        pad=20
    )

    ax.axis("off")
    ax.margins(x=0.07, y=0.25)

    plt.tight_layout()

    return fig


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
    value=len(locations)
)

st.markdown("### Complete Location Network")

st.markdown("""
<div class="info-card">
    <p>🟣 All locations are connected according to the original network diagram.</p>
    <p>Each circle represents a location and each line represents a connection.</p>
</div>
""", unsafe_allow_html=True)

fig = draw_network()

st.pyplot(
    fig,
    use_container_width=True
)

plt.close(fig)


# ==========================================
# BFS SHORTEST PATH ALGORITHM
# ==========================================

def bfs_shortest_path(graph, start, destination):

    # Initialize queue with selected starting location

    queue = deque([start])

    discovered = {start}

    explored = []

    parent = {start: None}

    animation_steps = []

    while queue:

        # Remove first location from queue

        current = queue.popleft()

        # Mark current location as explored

        explored.append(current)

        # If destination is reached, stop searching

        if current == destination:

            animation_steps.append({
                "current": current,
                "explored": list(explored),
                "discovered": set(discovered),
                "queue": list(queue)
            })

            break

        # Explore only actual neighbouring locations

        for neighbour in graph[current]:

            if neighbour not in discovered:

                discovered.add(neighbour)

                parent[neighbour] = current

                queue.append(neighbour)

        # Save animation state AFTER queue update

        animation_steps.append({
            "current": current,
            "explored": list(explored),
            "discovered": set(discovered),
            "queue": list(queue)
        })

    # Check whether destination was reached

    if destination not in parent:

        return None, explored, animation_steps

    # Reconstruct shortest path

    path = []

    current = destination

    while current is not None:

        path.append(current)

        current = parent[current]

    path.reverse()

    return path, explored, animation_steps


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

speed = st.slider(
    "ANIMATION SPEED",
    min_value=0.1,
    max_value=1.5,
    value=0.6,
    step=0.1
)

find_button = st.button(
    "🚀 FIND & ANIMATE SHORTEST ROUTE",
    use_container_width=True
)


# ==========================================
# ROUTE ANIMATION AND RESULT
# ==========================================

if find_button:

    if start == destination:

        st.success(
            f"You are already at {destination}. "
            "No connections are required."
        )

        same_fig = draw_network(
            explored=[start],
            discovered=[start],
            current=start,
            start=start,
            destination=destination,
            final_path=[start],
            title="START AND DESTINATION ARE THE SAME"
        )

        st.pyplot(same_fig, use_container_width=True)
        plt.close(same_fig)

    else:

        path, traversal, animation_steps = bfs_shortest_path(
            graph,
            start,
            destination
        )

        if path:

            st.markdown("---")

            st.markdown(
                '<div class="section-title">03 | Live BFS Animation</div>',
                unsafe_allow_html=True
            )

            st.write(
                f"Searching from **{start}** to **{destination}**."
            )

            # Animation legend

            st.markdown("""
            <div class="info-card">
                <h3>Animation Colour Guide</h3>
                <p>🟡 <b>Yellow:</b> Current location being explored.</p>
                <p>🔵 <b>Blue:</b> Already explored locations.</p>
                <p>🟢 <b>Green:</b> Selected start / final shortest path.</p>
                <p>🔴 <b>Red:</b> Selected destination.</p>
                <p>🟣 <b>Light Purple:</b> Unvisited locations.</p>
            </div>
            """, unsafe_allow_html=True)

            st.write("")

            # Animation placeholders

            animation_area = st.empty()
            status_area = st.empty()
            queue_area = st.empty()
            progress_area = st.empty()

            total_steps = len(animation_steps)

            # Play BFS animation

            for index, step in enumerate(animation_steps):

                current = step["current"]

                fig = draw_network(
                    explored=step["explored"],
                    discovered=step["discovered"],
                    current=current,
                    start=start,
                    destination=destination,
                    title=f"BFS EXPLORATION | STEP {index + 1}"
                )

                with animation_area.container():

                    st.pyplot(
                        fig,
                        use_container_width=True
                    )

                plt.close(fig)

                # Display current search details

                status_area.markdown(
                    f"""
                    <div class="info-card">
                        <h3>Current BFS Exploration</h3>
                        <p><b>Starting Location:</b> {start}</p>
                        <p><b>Current Location:</b> {current}</p>
                        <p><b>Destination:</b> {destination}</p>
                        <p><b>Explored Locations:</b>
                        {" → ".join(step["explored"])}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # Display updated queue

                queue_text = (
                    " → ".join(step["queue"])
                    if step["queue"]
                    else "Empty"
                )

                queue_area.markdown(
                    f"""
                    <div class="info-card">
                        <h3>Live Queue (FIFO)</h3>
                        <p>{queue_text}</p>
                        <p><b>Queue Size:</b> {len(step["queue"])}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                progress_area.progress(
                    (index + 1) / total_steps,
                    text=f"Exploring {current}"
                )

                time.sleep(speed)

            # ==================================
            # FINAL SHORTEST ROUTE
            # ==================================

            st.success(
                f"Destination {destination} reached successfully!"
            )

            st.markdown(
                '<div class="section-title">04 | Shortest Path Result</div>',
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

            # Route metrics

            m1, m2, m3 = st.columns(3)

            with m1:

                st.metric(
                    "TOTAL LOCATIONS",
                    len(path)
                )

            with m2:

                st.metric(
                    "TOTAL CONNECTIONS",
                    len(path) - 1
                )

            with m3:

                st.metric(
                    "ALGORITHM",
                    "BFS"
                )

            # ==================================
            # FINAL ORIGINAL NETWORK DIAGRAM
            # ==================================

            st.markdown(
                "### Final Shortest Path on Original Network"
            )

            final_fig = draw_network(
                explored=traversal,
                discovered=traversal,
                start=start,
                destination=destination,
                final_path=path,
                title="FINAL SHORTEST ROUTE"
            )

            st.pyplot(
                final_fig,
                use_container_width=True
            )

            plt.close(final_fig)

            # ==================================
            # BFS SEARCH DETAILS
            # ==================================

            with st.expander("VIEW COMPLETE BFS SEARCH PROCESS"):

                st.markdown("### BFS Traversal Order")

                st.write(" → ".join(traversal))

                st.markdown("### Shortest Path")

                for i, location in enumerate(path):

                    st.write(
                        f"{i + 1}. {location}"
                    )

                st.markdown("### Search Information")

                st.write(
                    f"Starting location: {start}"
                )

                st.write(
                    f"Destination: {destination}"
                )

                st.write(
                    f"Locations explored: {len(traversal)}"
                )

                st.write(
                    f"Connections in shortest route: {len(path) - 1}"
                )

        else:

            st.error("No route found.")


# ==========================================
# WORKING PROCESS
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">05 | Working Process</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <p><b>Step 1:</b> Select the starting location.</p>
    <p><b>Step 2:</b> Select the destination.</p>
    <p><b>Step 3:</b> The starting location is added to the queue.</p>
    <p><b>Step 4:</b> BFS explores neighbouring locations level by level.</p>
    <p><b>Step 5:</b> Already discovered locations are skipped.</p>
    <p><b>Step 6:</b> The animation displays the exploration process.</p>
    <p><b>Step 7:</b> The search stops when the destination is reached.</p>
    <p><b>Step 8:</b> The shortest path is highlighted in green.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
<div class="info-card">
    <h3>Algorithm Complexity</h3>
    <p><b>Time Complexity:</b> O(V + E)</p>
    <p><b>Space Complexity:</b> O(V)</p>
    <p>
    V represents vertices (locations) and E represents
    edges (connections).
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# CONCLUSION
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">06 | Conclusion</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <p>
    PathFinder demonstrates the Breadth First Search algorithm
    through an interactive route network. It helps users
    understand graph representation, queue-based traversal,
    animated searching and shortest-path finding in an
    unweighted graph.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    PATHFINDER | ROUTE FINDING USING BFS
    <br>
    Developed using Python • Streamlit • NetworkX
</div>
""", unsafe_allow_html=True)
