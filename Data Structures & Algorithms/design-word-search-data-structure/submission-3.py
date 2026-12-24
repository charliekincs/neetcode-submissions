class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.is_end = True
        
    def search(self, word: str) -> bool:
        def backtrack(i, cur):
            if i == len(word):
                return cur.is_end
            if word[i] in cur.children:
                return backtrack(i + 1, cur.children[word[i]])
            if word[i] == '.':
                for ch, node in cur.children.items():
                    if backtrack(i + 1, node):
                        return True
            return False

        cur = self.root
        return backtrack(0, cur)
        
