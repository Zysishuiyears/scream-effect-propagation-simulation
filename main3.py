# -*- coding: utf-8 -*-
"""
Created on Mon May 22 23:50:42 2023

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
#信息传播过程计算
starting_point = 26
time_limit=30
prob=0.37
multiply = 1
times = np.linspace(0, time_limit,time_limit+1)

def mainrun(multiply,prob,starting):
    
    times = np.linspace(0, time_limit,time_limit+1)
    time_line = total_pulse(times,starting)
    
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
        
    
    S = list(G.nodes)
    S.remove(starting_point)
    I = [starting_point]
    E = []
    R = []

    G.add_node(starting_point, types = 'I')
    
        
    total =float(len(G.nodes))
    S_Ratio = [1]
    E_Ratio = [0]
    I_Ratio = [0]
    R_Ratio = [0]
    
    Pre_calculation(G)
    in_time_calculation1(G,0,time_line,multiply)
    S,E,I,R = spread(G, 0, S, E, I, R, prob)
    
    S_Ratio.append(len(S)/total)
    E_Ratio.append(len(E)/total)
    I_Ratio.append(len(I)/total)
    R_Ratio.append(len(R)/total)
    
    for t in range(1,time_limit):
        
        
        in_time_calculation2(G,t,time_line)
        S,E,I,R = spread(G, t, S, E, I, R, prob)
        
        S_Ratio.append(len(S)/total)
        E_Ratio.append(len(E)/total)
        I_Ratio.append(len(I)/total)
        R_Ratio.append(len(R)/total)
    
    return S_Ratio,E_Ratio,I_Ratio,R_Ratio
##################################################################################################
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(2,prob,-1)
Ratio_one = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(2,prob,0)
Ratio_two = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(2,prob,0.5)
Ratio_three = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(2,prob,0.75)
Ratio_four = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
S_Ratio,E_Ratio,I_Ratio,R_Ratio = mainrun(2,prob,0.8)
Ratio_five = np.array(E_Ratio)+np.array(I_Ratio)+np.array(R_Ratio)
#########################################################绘图
# 设置ggplot风格
plt.style.use('seaborn-v0_8-whitegrid')

plt.rcParams['font.family'] = ['sans-serif']
plt.rcParams['font.sans-serif'] = ['SimHei']

# 绘制图像
plt.plot(times, Ratio_one,marker='s',markersize=6, label='3')
plt.plot(times, Ratio_two,marker='o',markersize=6, label='1.7')
plt.plot(times, Ratio_three,marker='^',markersize=6, label='1')
plt.plot(times, Ratio_four,marker='D',markersize=6, label='0.7')
plt.plot(times, Ratio_five,marker='d',markersize=6, label='0.4')

plt.legend(loc='lower right', title='脉冲函数峰值大小',fontsize='large')
plt.grid(True)
# 添加标签和标题
plt.xlabel('时间')
plt.ylabel('比例')
plt.title('不同脉冲函数峰值下R节点所占比例随时间变化图')

# 显示图像
plt.show()


#####################################数据输出
total =324
one_n = [item * total for item in Ratio_one]
two_n = [item * total for item in Ratio_two]
three_n = [item * total for item in Ratio_three]
four_n = [item * total for item in Ratio_four]
five_n = [item * total for item in Ratio_five]

data3 = {'Time': times, '3': one_n, '1.7': two_n, '1': three_n, '0.7': four_n, '0.4' : five_n} 
df3 = pd.DataFrame(data3)
df3.to_csv('df3.csv')
