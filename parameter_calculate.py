# -*- coding: utf-8 -*-
"""
Created on Sat May 13 16:47:13 2023

@author: 23783
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import statistics
import random
from leadrank import LR

#############################################################
def degree_calculate(G):
    for node1 in list(G.nodes):
        in_degree = G.in_degree(node1)
        out_degree = G.out_degree(node1)
        G.add_node(node1, in_degree=in_degree)
        G.add_node(node1, out_degree=out_degree)

#############################################################
def Upstream_Nodes(G,node):
    nodes = G.predecessors(node)
    return list(nodes)


def Downstream_Nodes(G,node):
    nodes = G.successors(node)
    return list(nodes)

#############################################################
def weight_bias_factor(G,node,node1): #由node1指向node
    
    if node1 not in Upstream_Nodes(G,node):
        raise ValueError('That node does not have a influence on the current node!')
        
    Denominator = 0
    for node2 in Upstream_Nodes(G,node):
        Denominator +=G.get_edge_data(node2, node)['weight']
    
    if Denominator==0:
        factor=0
    else:
        factor = G.get_edge_data(node1, node)['weight']/Denominator
    return factor


#############################################################
def f(G,node):
    return G.nodes[node]['LR']

def g(t,time_line):
    return time_line[t]

def Proactive_Influence(G,t,time_line):
    nodes=list(G.nodes)
    for node1 in nodes:
        w_Proactive = f(G,node1)*g(t,time_line)
        G.add_node(node1, Proactive_Influence_value =w_Proactive)

#############################################################
def Passive_influence1(G,t):
    nodes=list(G.nodes)
    for node in nodes:
        Upstream_Node = Upstream_Nodes(G,node)
        w_Passive = 0
        for node1 in list(Upstream_Node):
            w_Passive+= G.nodes[node1]['Proactive_Influence_value']*weight_bias_factor(G,node,node1)
        
        G.add_node(node, Passive_Influence_value =w_Passive)

def Passive_influence2(G,t):
    nodes=list(G.nodes)
    for node in nodes:
        Upstream_Node = Upstream_Nodes(G,node)
        w_Passive = 0
        for node1 in list(Upstream_Node):
            w_Passive+= G.nodes[node1]['Proactive_Influence_value']*weight_bias_factor(G,node,node1)
        
        G.nodes[node]['Passive_Influence_value'] = w_Passive+G.nodes[node]['Passive_Influence_value']/3

#############################################################
def Thresholds(G,Multiple):
    Passive_influence_list = list(nx.get_node_attributes(G, 'Passive_Influence_value').values())
    
    # 计算均值
    mean_value = statistics.mean(Passive_influence_list)*Multiple

    # 计算方差
    variance_value = statistics.variance(Passive_influence_list)
    
    # 生成阈值
    thresholds = [random.gauss(mean_value, variance_value) for _ in range(len(G.nodes))]
    
    nodes = list(G.nodes)
    for i in range(len(nodes)):
        G.add_node(nodes[i], Threshold=thresholds[i])

def judgement(G):
    nodes = list(G.nodes)
    for node1 in nodes:
        if (G.nodes[node1]['Threshold']>=G.nodes[node1]['Passive_Influence_value']):
            G.add_node(node1, Indicator=0)
        else:
            G.add_node(node1, Indicator=1)

#############################################################
def Pre_calculation(G):
    degree_calculate(G)
    LR(G)    

def in_time_calculation1(G,t,time_line,Multiple):
    Proactive_Influence(G,t,time_line)
    Passive_influence1(G,t)
    Thresholds(G,Multiple)
    judgement(G)
    
def in_time_calculation2(G,t,time_line):
    Proactive_Influence(G,t,time_line)
    Passive_influence2(G,t)
    judgement(G)

