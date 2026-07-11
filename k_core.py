# -*- coding: utf-8 -*-
"""
Created on Tue May 23 00:57:45 2023

@author: 23783
"""

import networkx as nx

def k_core(graph, k):
    # 创建图的副本，以避免修改原始图
    graph_copy = graph.copy()

    # 初始化核心编号字典，用于存储每个节点的核心编号
    core_numbers = {}

    # 计算每个节点的初始度数
    degrees = dict(graph_copy.degree())

    # 迭代处理每个节点，直到图中不再存在度数小于k的节点
    while graph_copy:
        # 找到当前图中度数最小的节点
        min_degree = min(degrees.values())
        if min_degree > k:
            break

        # 找到度数最小的节点列表
        min_degree_nodes = [node for node, degree in degrees.items() if degree == min_degree]

        # 依次删除度数最小的节点，并更新图中剩余节点的度数
        for node in min_degree_nodes:
            core_numbers[node] = min_degree
            graph_copy.remove_node(node)
            del degrees[node]

        # 更新与删除节点相邻的节点的度数
        for node in min_degree_nodes:
            for neighbor in graph_copy.neighbors(node):
                if neighbor in degrees:
                    degrees[neighbor] -= 1

    # 返回核心编号字典
    return core_numbers

# 创建一个图
graph = nx.Graph()
graph.add_edges_from([(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4), (4, 5), (4, 6)])
nx.draw(graph, with_labels=True)
graph.remove_node(3)
nx.draw(graph, with_labels=True)
graph.remove_node(4)
nx.draw(graph, with_labels=True)
# 计算k-core
k = 2
core_numbers = k_core(graph, k)

# 打印每个节点的核心编号
for node, core_number in core_numbers.items():
    print(f"Node {node}: Core Number {core_number}")

