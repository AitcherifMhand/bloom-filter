# -*- coding: utf-8 -*-

"""

Module that implements a Bloom filter.

Note: Author
      [Dpt Informatique - FST - Univ. Lille](http://portail.fil.univ-lille1.fr)
      2021
"""
import hash_functions

class BloomFilter:
    
    def __init__ (self, n, hashes):
        """
        Creates a new empty Bloom filter of size $2^n$
        
        Args:
          n (int): the log of the size of the filter (the filter will be of size $2^n$)
          hashes (HashFunctions): the hash functions
        """
        pass
        self.filters=[False for i in range(2**n)]
        self.hash_func=hashes        

    def add (self, e):
        """
        Adds `e` to the Bloom filter.

        Args:
          e (any): The element to be added
        """
        pass
        for i in range(self.hash_func.nb_functions()) :
            pos = self.hash_func.hash(i,e)%len(self.filters)
            self.filters[pos]=True

    def contains (self, e):
        """
        Returns True if `e` is stored in the Bloom filter

        Args:
          e (any): The element to be tested

        Returns:
          (bool): whether the element has (probably) been added to the Bloom filter
        """
        pass
        res=0
        for i in range(self.hash_func.nb_functions()) :
            pos = self.hash_func.hash(i,e)%len(self.filters)
            if self.filters[pos]==True:
                res=res+1
        return res == self.hash_func.nb_functions()
    
    def __contains__(self, e):
        return self.contains(e)
