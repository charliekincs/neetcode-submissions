class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        
        
    def insert(self, word: str) -> None:
        cur = self.root
        i = 0
        while i < len(word) and word[i] in cur.children:
            cur = cur.children[word[i]]
            i += 1

        while i < len(word):
            cur.children[word[i]] = TrieNode()
            cur = cur.children[word[i]]
            i += 1
        cur.is_end = True
        

    def search(self, word: str) -> bool:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return cur.is_end
        

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for ch in prefix:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return True
        
        