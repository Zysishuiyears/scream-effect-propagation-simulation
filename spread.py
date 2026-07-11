# -*- coding: utf-8 -*-
"""
Created on Thu May 18 09:38:02 2023

@author: 23783
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import statistics
import random
import parameter_calculate

def S_to_E(G,S,E,I,t,prob):
    for node in I:
        down_neighbours = parameter_calculate.Downstream_Nodes(G, node)
        for node1 in down_neighbours:
            if G.nodes[node1]['types']=='S':
                if G.nodes[node1]['Indicator']==1:
                    G.add_node(node1, types='E')
                    dual_time = np.random.geometric(prob)
                    G.add_node(node1, dual=dual_time+t)
                    
                    E.append(node1)
                    S.remove(node1)
            else:
                pass
    return S,E


def E_to_I(G,E,I,t):
    E_hat = E[:]
    for node in E_hat:
        if t==G.nodes[node]['dual']:
            G.add_node(node, types='I')
            E.remove(node)
            I.append(node)
    return E,I


def I_to_R(G,I,R):
    I_hat = I[:]
    for node in I_hat:
        judge=1
        down_neighbours=parameter_calculate.Downstream_Nodes(G, node)
        for node1 in down_neighbours:
            judge=judge*int((G.nodes[node1]['types']!='S')and(G.nodes[node1]['types']!='E'))
        if judge==1:
            G.add_node(node1, types='R')
            I.remove(node)
            R.append(node)
    return I,R


def spread(G,t,S,E,I,R, prob):
    S,E=S_to_E(G, S, E, I, t, prob)
    E,I=E_to_I(G,E,I,t)
    I,R=I_to_R(G,I,R)
    return S,E,I,R
    