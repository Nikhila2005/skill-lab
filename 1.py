"""
The "Global Autocomplete" System (Tries) 

Problem: Build a Trie-based system that stores 1 million strings. Implement a 
function that returns the top 5 most frequent suggestions for a given prefix. 

 Complexity Requirement: The prefix search must be O(L), where L is the length of 
the prefix, regardless of the dictionary size.

"""

from collections import defaultdict
import heapq

class TrieNode:
    def __init__(self):
        self.children = {}
        self.freq = defaultdict(int)  # word -> frequency
        self.is_end = False


class AutocompleteSystem:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.freq[word] += 1
        node.is_end = True

    def get_top5(self, prefix):
        node = self.root

        # Traverse prefix → O(L)
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]

        # Get top 5 frequent words
        return heapq.nlargest(5, node.freq, key=node.freq.get)


# Example
ac = AutocompleteSystem()
words = ["apple", "app", "application", "apply", "app", "app", "apex"]
for w in words:
    ac.insert(w)

print(ac.get_top5("app"))