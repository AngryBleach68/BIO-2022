# -*- coding: utf-8 -*-
"""
Created on Fri Jan  7 15:29:52 2022

@author: Aastha
"""

print('Aastha Popat')
print('King\'s Maths School')


alphabet = [chr(x) for x in range(97,123)]



order = input('Please enter the order of the parked cars:  ')

listed_order = []

for character in order:
    listed_order.append(character)
    
    
    
preference_lists = []

#ideal preference list if everyone got their first preference
preference_list = ''

for letter in alphabet:
    if letter in order:
        preference = listed_order.index(letter)
        
        spot = chr(preference+65)
        
        preference_list += spot
    
    else:
        break
    
preference_lists.append(preference_list)


#if the car directly on the left is a car that went before, that is a
#possible place for the car
          
    
def give_ith_pref(pref_list,i):
    pref_list = pref_list.sort()
    print(preference_lists[i])
  