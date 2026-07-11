# -*- coding: utf-8 -*-
"""
Created on Sun May 14 09:08:03 2023

@author: 23783
"""

import networkx as nx
import numpy as np

def leader_rank(G, alpha=0.85, max_iterations=100, tol=1e-6):
    G = G.copy()
    node_weights = {node: 1.0 for node in G.nodes()}

    for _ in range(max_iterations):
        prev_weights = node_weights.copy()

        for node in G.nodes():
            rank = 0.0
            for neighbor in G.predecessors(node):
                rank += node_weights[neighbor] / G.out_degree(neighbor)

            node_weights[node] = alpha * rank + (1 - alpha)

            

        weight_diffs = [abs(node_weights[node] - prev_weights[node]) for node in G.nodes()]
        if max(weight_diffs) < tol:
            break

    return node_weights

def LR(G):
    node_weights=leader_rank(G, alpha=0.85, max_iterations=100, tol=1e-6)
    
    # 根据字典的值进行排序，并返回排序后的键列表
    sorted_nodes = sorted(node_weights, key=node_weights.get, reverse=True)
    
    n = len(sorted_nodes)
    for i in range(len(sorted_nodes)):
        G.add_node(sorted_nodes[i], LR=1-i/n)
        

# # 创建一个有向图
# G = nx.DiGraph()
# G.add_edges_from([(1, 2), (1, 3), (2, 3), (3, 4), (4, 1)])

# # 计算 LeaderRank
# node_weights = leader_rank(G)

# # 输出节点的权重
# LR(G)
