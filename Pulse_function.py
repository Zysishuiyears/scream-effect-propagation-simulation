# -*- coding: utf-8 -*-
"""
Created on Sun May 14 09:10:36 2023

@author: 23783
"""
import numpy as np
import matplotlib.pyplot as plt

e = 2.71828183


def pulse_function(t, t_on, t_off,starting):
    """脉冲函数"""
    pulse = np.zeros_like(t)
    for i in range(t_on,t_off+1):
        time = i-t_on
        pulse[i] = (1/3)**(starting+time/3) 
    return pulse

def total_pulse(t,starting):
    base = np.ones(len(t))
    total_pulse = np.zeros(len(t))
    for i in range(1,len(total_pulse)-6):
        pulse=pulse_function(t, i, i+6,starting)
        total_pulse = total_pulse + pulse/np.sqrt(i)
        
    total_pulse = total_pulse+base
    return total_pulse
    

# 设置时间轴
t = np.linspace(0, 100,101)

# 调用脉冲函数生成脉冲信号
t_on = 2  # 脉冲开始时间
t_off = 8 # 脉冲结束时间
amplitude = 1  # 脉冲幅度
pulse = total_pulse(t,-1)

# 绘制脉冲信号
plt.plot(t, pulse)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('Pulse Function')
plt.grid(True)
plt.show()

