# -*- coding: utf-8 -*-

import random
from hash_functions import HashFunctions
from bloomfilter import BloomFilter

def random_word ():
    """
    Returns:
      (str): a word with random letters whose length is between 4 and 7.
    """
    letters = [ chr(i) for i in range(ord('a'),ord('z')+1) ] + [ chr(i) for i in range(ord('A'),ord('Z')+1) ]
    length = 4 + random.randint(0,4)
    str = ""
    for i in range(length):
        str = str + random.choice(letters)
    return str

if __name__ == "__main__":
    # hashes = HashFunctions(8)
    # bf = BloomFilter(3, hashes)
    # w = random_word()
    # bf.add("timoleon")
    # if bf.contains("timoleon"):
    #     print("%s est present" % ("timoleon"))
    # if bf.contains(w):
    #     print("%s est present" % (w))
    f = open('res.txt', 'x')
    cpt = 0
    falsePositives = 0
    I =set()
    for mot_a_inserer in range (2**10+1):
        I.add(random_word())
    for n in range(1,9):
        for t in range(10,21):
            bf = BloomFilter(t,HashFunctions(n))
            for mot in I:
                bf.add(mot)
            for k in range(2**14):
                u = random_word()
                if u not in I :
                    cpt += 1
                    if bf.contains(u):
                        falsePositives += 1
            f.write(str(t))
            f.write(" ")
            f.write(str(n))
            f.write(" ")
            f.write(str(cpt))
            f.write(" ")
            f.write(str(falsePositives))
            f.write(" ")
            f.write(str(round((falsePositives/cpt),6)))
            f.write("\n")
            cpt = 0
            falsePositives = 0
        f.write("\n")
        f.write("\n")

    
