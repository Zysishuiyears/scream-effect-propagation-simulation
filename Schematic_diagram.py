# -*- coding: utf-8 -*-
"""
Created on Sat May 27 14:21:47 2023

@author: 23783
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import statistics
import random
from random_function import random_mi
from parameter_calculate import Pre_calculation,in_time_calculation1,in_time_calculation2
from Pulse_function import total_pulse
from spread import spread


import networkx as nx
import random

# 创建一个有向图
G = nx.DiGraph()

# 添加 16 个节点到有向图中
nodes = range(16)
G.add_nodes_from(nodes)

# 随机生成一些边连接节点
num_edges = 20  # 要生成的边的数量

for _ in range(num_edges):
    # 随机选择两个不同的节点进行连接
    source = random.choice(nodes)
    target = random.choice(nodes)
    while source == target:  # 确保选择的两个节点不相同
        target = random.choice(nodes)

    # 添加边到有向图
    G.add_edge(source, target)
    

pos = nx.nx_agraph.graphviz_layout(G, prog='dot', root=None)

nx.draw(G, pos=pos, with_labels=True, node_color='lightblue', edge_color='gray', font_weight='bold')