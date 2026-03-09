import itertools
import networkx as nx
import plotly.graph_objects as go

# function to create lexicographic power graph
def create_graph(level):

    vertices = list(itertools.product([1,2,3], repeat=level))

    G = nx.Graph()
    G.add_nodes_from(vertices)

    for u in vertices:
        for v in vertices:
            if u < v:
                for i in range(level):
                    if u[i] != v[i]:
                        G.add_edge(u,v)
                        break

    return G, vertices


# create graphs
G1, V1 = create_graph(1)
G2, V2 = create_graph(2)
G3, V3 = create_graph(3)


# function to convert graph to plotly traces
def graph_trace(G, vertices):

    pos = {v:tuple(list(v)+[0]*(3-len(v))) for v in vertices}

    x_nodes = [pos[v][0] for v in vertices]
    y_nodes = [pos[v][1] for v in vertices]
    z_nodes = [pos[v][2] for v in vertices]

    node_trace = go.Scatter3d(
        x=x_nodes,
        y=y_nodes,
        z=z_nodes,
        mode='markers',
        marker=dict(size=6,color='black')
    )

    x_edges=[]
    y_edges=[]
    z_edges=[]

    for e in G.edges():
        x_edges += [pos[e[0]][0],pos[e[1]][0],None]
        y_edges += [pos[e[0]][1],pos[e[1]][1],None]
        z_edges += [pos[e[0]][2],pos[e[1]][2],None]

    edge_trace = go.Scatter3d(
        x=x_edges,
        y=y_edges,
        z=z_edges,
        mode='lines',
        line=dict(width=2)
    )

    return edge_trace, node_trace


edge1,node1 = graph_trace(G1,V1)
edge2,node2 = graph_trace(G2,V2)
edge3,node3 = graph_trace(G3,V3)


fig = go.Figure()

fig.add_trace(edge1)
fig.add_trace(node1)

fig.frames = [
    go.Frame(data=[edge1,node1],name="P3"),
    go.Frame(data=[edge2,node2],name="P3_P3"),
    go.Frame(data=[edge3,node3],name="P3_P3_P3")
]

fig.update_layout(
    title="Lexicographic Power Animation",
    updatemenus=[{
        "type":"buttons",
        "buttons":[
            {"label":"Play",
             "method":"animate",
             "args":[None]}
        ]
    }]
)

fig.show()
fig.write_html("p3developp3p3p3.html")