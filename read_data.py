# -*- coding: utf-8 -*-
"""
Created on Thu May  4 15:33:42 2023

@author: 23783
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

num=str(0)

edges_df = pd.read_csv("facebook/0.edges", sep=" ", header=None, names=["user1", "user2"])

G = nx.DiGraph()
for i in range(len(edges_df)):
    G.add_edge(edges_df.iloc[i,0],edges_df.iloc[i,1])


node_list=list(G.nodes)

nodes_df = pd.DataFrame({'ID': node_list, 'Label': node_list})

nodes_df.to_csv('nodes.csv')
edges_df.to_csv('edges.csv')


# # 使用spring layout算法排列节点
# pos = nx.kamada_kawai_layout(G)

# # 设置节点的大小和颜色
# node_size = [d * 100 for d in dict(G.degree()).values()]
# node_color = list(range(len(G)))

# # 设置边的样式
# edge_width = 1.5
# edge_color = 'gray'

# # 绘制图像
# nx.draw_networkx_nodes(G, pos, node_size=50, node_color=node_color, cmap=plt.cm.Blues)
# nx.draw_networkx_edges(G, pos, width=edge_width, edge_color=edge_color)
# plt.axis('off')
# plt.show()
