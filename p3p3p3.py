import itertools
import networkx as nx
import plotly.graph_objects as go

vertices = list(itertools.product([1,2,3], repeat=3))

level1=[]
level2=[]
level3=[]

for u in vertices:
    for v in vertices:
        if u < v:

            if u[0] != v[0]:
                level1.append((u,v))

            elif u[1] != v[1]:
                level2.append((u,v))

            elif u[2] != v[2]:
                level3.append((u,v))


pos={v:(v[0],v[1],v[2]) for v in vertices}


def make_edges(edges,color):

    x=[]
    y=[]
    z=[]

    for e in edges:

        x += [pos[e[0]][0],pos[e[1]][0],None]
        y += [pos[e[0]][1],pos[e[1]][1],None]
        z += [pos[e[0]][2],pos[e[1]][2],None]

    return go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode="lines",
        line=dict(width=4,color=color)
    )


edge1 = make_edges(level1,"red")
edge2 = make_edges(level2,"blue")
edge3 = make_edges(level3,"green")

nodes = go.Scatter3d(
    x=[pos[v][0] for v in vertices],
    y=[pos[v][1] for v in vertices],
    z=[pos[v][2] for v in vertices],
    mode="markers",
    marker=dict(size=6,color="white")
)

fig = go.Figure(data=[edge1,edge2,edge3,nodes])

fig.write_html("p3p3p3.html")