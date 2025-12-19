# -*- coding: utf-8 -*-
"""
Created on Fri Sep 13 10:15:59 2019

@author: GFQ7OI7
"""

def multiple(nrr):
    iss=0
    sum =0
    while(iss < nrr):
        if(not(iss%3) or not(iss%5)):
            print('\n %d'%iss)
            sum = sum +iss
        iss = iss +1
    return sum
   
print ('Sum = %d'%multiple(1000))