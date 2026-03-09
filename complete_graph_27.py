import itertools
import networkx as nx
import plotly.graph_objects as go

# Create graph
G = nx.Graph()

# Generate vertices (3×3×3)
vertices = list(itertools.product([1,2,3], repeat=3))
G.add_nodes_from(vertices)

# Add ALL possible edges
for i in range(len(vertices)):
    for j in range(i+1, len(vertices)):
        G.add_edge(vertices[i], vertices[j])

# Assign 3D positions
pos = {v:(v[0],v[1],v[2]) for v in vertices}

# Nodes
node_trace = go.Scatter3d(
    x=[pos[v][0] for v in vertices],
    y=[pos[v][1] for v in vertices],
    z=[pos[v][2] for v in vertices],
    mode='markers',
    marker=dict(size=6)
)

# Edges
x_edges=[]
y_edges=[]
z_edges=[]

for e in G.edges():
    x_edges += [pos[e[0]][0], pos[e[1]][0], None]
    y_edges += [pos[e[0]][1], pos[e[1]][1], None]
    z_edges += [pos[e[0]][2], pos[e[1]][2], None]

edge_trace = go.Scatter3d(
    x=x_edges,
    y=y_edges,
    z=z_edges,
    mode='lines',
    line=dict(width=1)
)

# Plot graph
fig = go.Figure(data=[edge_trace,node_trace])

fig.update_layout(
    title="Complete Graph K27 (351 edges)",
    showlegend=False
)

fig.show()

print("Vertices:", G.number_of_nodes())
print("Edges:", G.number_of_edges())
fig.write_html("complete_graph_27.html")