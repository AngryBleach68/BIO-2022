# -*- coding: utf-8 -*-
"""
Created on Fri Jan  7 14:09:22 2022

@author: Aastha
"""

print('Aastha Popat')
print('King\'s Maths School')

alphabet = {chr(x):x-64 for x in range(65,91)}

cipher_text = input('Please enter your ciphertext:  ')


new_cipher_text = []

for i in range(len(cipher_text)-1,-1,-1):
    new_cipher_text.append(cipher_text[i])
    
plain_text = []

for i in range(len(new_cipher_text)-1):
    original = alphabet[new_cipher_text[i]] - alphabet[new_cipher_text[i+1]]
    
    if original < 1:
        original += 26
        
        
    plain_text.append(chr(original+64))
    

plain_text2 = [cipher_text[0]]

for i in range(len(plain_text)-1,-1,-1):
    plain_text2.append(plain_text[i])
    

plain = ''

for character in plain_text2:
    plain += character
    
print(plain)




    