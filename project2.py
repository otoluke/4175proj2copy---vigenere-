# Vigenere Cipher cryptoanalysis, finding correct m and using that to determine key word
# Group members: Otoniel Bobé Cummings
import numpy as np
import pandas as pd
from collections import deque

# list of key word alphabets to be appended to
key_word = []

# table building variables and lists
column_count = 0
table_header =[]
table_data = []

# frequency table of alphabets used in english language
p = [0.082, 0.015, 0.028, 0.043, 0.127, 0.022, 0.020, 
                0.061, 0.070, 0.002, 0.008, 0.040, 0.024, 0.067,
                0.075, 0.019, 0.001, 0.060, 0.063, 0.091, 0.028, 
                0.010, 0.023, 0.001, 0.020, 0.001]
# index of coincidence of alphabet frequency table
p_ic = 0.065 


def build_table(current_m_dot):
    global column_count
    column_count += 1
    table_header.append(f"m{column_count}")
    table_data.append(np.round(current_m_dot*100,decimals=2))
def print_table():
    dataFrame = pd.DataFrame(np.column_stack(table_data),columns=table_header)
    print("g" + str(dataFrame))


def build_numbered_text():
    # setup loop for index of coincidence on substrings
    text = input("Enter the Vigenere ciphered text (must be all caps): \n")
    # the guessed key word length, m 
    key_length = int(input("Enter the proposed key word length: "))

    #convert alphabets in the text to their numeric versions
    number_text = []
    for c in text:
        number_text.append((ord(c) - ord('A')))

    # create substrings by putting each integer representation for text characters
    # into the correct substring bucket (if m = 7, there's 7 buckets/elements in the list) using modulus logic
    substrings = [ [] for _ in range(key_length)]
    for i,c in enumerate(number_text):
        # substring bucket for current character
        substring_index = i % key_length
        substrings[substring_index].append(c)
    return substrings



# calculate the index of coincidence for each substring and compute dot products
def find_keyword():
    substring_list = build_numbered_text()
    for substring in substring_list:
        #print substring characters
        print(f"y{substring_list.index(substring)+1} substring: ")
        for i,c in enumerate(substring):
            print(chr(c + ord('A')),end="")

        # summation of (count of each alphabet * (count of each alphabet-1)
        summation = 0
        #index of coincidence for current substring
        cur_ioc = 0
        # length of substring
        len_sub = len(substring)
        
        # list of dot products of p and v 
        # (defined by the following loop) for current substring
        m_dot = [[] for _ in range(26)]
        # probability of letter in substring
        q = [[] for _ in range(26)]
        # compute the index of coincidence and ciclically
        # shifted list of lists for current substring
        for j in range(26):
            # number of times letter appears in substring
            freq = substring.count(j)

            q[j] = freq / len_sub
            # list of lists of variants of q 
            # cyclically shifted by i steps 
            v = [[] for _ in range(26)]
            for k in range(26):
                temp = deque(q) # turn q into a deque for ciclical shifting
                temp.rotate(-k) # shifts deque left by a number k
                v[k] = list(temp) # stores result in list


            summation += (freq * (freq-1))
        cur_ioc = summation / ( len_sub * (len_sub-1) )
        print(f"\nIC =  {cur_ioc:.5f}\n")
        # compute dot products for each possible alphabet in text
        for x in range(26):
            m_dot[x] = np.dot(p,v[x]) 
        # turns float elements in python list to array float elements for computation
        m_dot = np.array(m_dot) 
        build_table(m_dot)
        # most likely alphabet for key word letter i, 
        # where i is current substring number of substring_list
        most_likely_val = np.argmin(np.abs(m_dot - p_ic))
        most_likely_char =  chr(most_likely_val + ord('A'))
        key_word.append(most_likely_char)
    return key_word

find_keyword()
print_table()
print("Guessed key word: " + "".join(key_word).lower())