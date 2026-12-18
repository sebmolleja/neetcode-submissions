class TrieNode:

    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root

        def dfs(node, j):
            for i in range(j, len(word)):
                char = word[i]

                if char == '.':
                    for child in node.children.values():
                        if dfs(child, i + 1):
                            return True
                    return False
                else:
                    if char not in node.children:
                        return False
                    node = node.children[char]

            return node.is_end
        
        return dfs(node, 0)
                
            
        
