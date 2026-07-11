# -*- coding: utf-8 -*-
"""
Created on Tue May 23 00:52:28 2023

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

##################################################################################################
#read in the data
node_data = pd.read_csv('nodes.csv')
edge_data = pd.read_csv('edges.csv')

G = nx.DiGraph()

for i in range(len(node_data)):
    G.add_node(node_data.iloc[i,0], label=node_data.iloc[i,1], types = 'S')


n = len(edge_data)
weights = random_mi(2.0,n)
for i in range(n):
    G.add_edge(edge_data.iloc[i,0], edge_data.iloc[i,1], weight = weights[i])
    
################################################################################################## 
#信息传播过程计算
starting_point = 177
time_limit=30
prob=0.37
multiply = 1
starting = -1

times = np.linspace(0, time_limit,time_limit+1)
time_line = total_pulse(times,starting)

def mainrun(G,multiply,prob,core):
    
    core = nx.k_core(G,k=core)
    H = G.copy()
    for node in list(core.nodes):
        H.remove_node(node)
    
    S = list(H.nodes)
    S.remove(starting_point)
    I = [starting_point]
    E = []
    R = []

    H.add_node(starting_point, types = 'I')
    
        
    total =float(len(G.nodes))
    S_Ratio = [1]
    E_Ratio = [0]
    I_Ratio = [0]
    R_Ratio = [0]
    
    Pre_calculation(H)
    in_time_calculation1(H,0,time_line,multiply)
    S,E,I,R = spread(H, 0, S, E, I, R, prob)
    
    S_Ratio.append(len(S)/total)
    E_Ratio.append(len(E)/total)
    I_Ratio.append(len(I)/total)
    R_Ratio.append(len(R)/total)
    
    for t in range(1,time_limit):
        
        
        in_time_calculation2(H,t,time_line)
        S,E,I,R = spread(H, t, S, E, I, R, prob)
        
        S_Ratio.append(len(S)/total)
        E_Ratio.append(len(E)/total)
        I_Ratio.append(len(I)/total)
        R_Ratio.append(len(R)/total)
    
    return S_Ratio,E_Ratio,I_Ratio,R_Ratio
##################################################################################################
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(G,multiply,prob,43)
Ratio_one = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(G,multiply,prob,40)
Ratio_two = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(G,multiply,prob,32)
Ratio_three = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(G,multiply,prob,26)
Ratio_four = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(G,multiply,prob,16)
Ratio_five = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
#########################################################绘图
# 设置ggplot风格
plt.style.use('seaborn-v0_8-whitegrid')

plt.rcParams['font.family'] = ['sans-serif']
plt.rcParams['font.sans-serif'] = ['SimHei']

# 绘制图像
plt.plot(times, Ratio_one,marker='s',markersize=6, label='初始网络')
plt.plot(times, Ratio_two,marker='o',markersize=6, label='去除40-核')
plt.plot(times, Ratio_three,marker='^',markersize=6, label='去除32-核')
plt.plot(times, Ratio_four,marker='D',markersize=6, label='去除26-核')
plt.plot(times, Ratio_five,marker='d',markersize=6, label='去除16-核')

plt.legend(title='传播网络')#,fontsize='large')
plt.grid(True)
# 添加标签和标题
plt.xlabel('时间')
plt.ylabel('比例')
plt.title('去除不同k-核的网络R节点所占比例随时间变化图')

# 显示图像
plt.show()

########################################数据输出
total =324
one_n = [item * total for item in Ratio_one]
two_n = [item * total for item in Ratio_two]
three_n = [item * total for item in Ratio_three]
four_n = [item * total for item in Ratio_four]
five_n = [item * total for item in Ratio_five]

data4 = {'Time': times, '初始数据': one_n, '去除40-核': two_n, '去除32-核': three_n, '去除26-核': four_n, '去除16-核' : five_n} 
df4 = pd.DataFrame(data4)
df4.to_csv('df4.csv')
