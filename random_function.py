# -*- coding: utf-8 -*-
"""
Created on Sun May 14 15:49:32 2023

@author: 23783
"""
import pandas as pd
import numpy as np 
import random 

def random_mi(alpha,size):
    u = np.random.uniform(0, 0.8, size)
    
    random_data = (1 - u) ** (-1 / (alpha - 1))
    
    random_data=random_data/max(random_data)
    return random_data