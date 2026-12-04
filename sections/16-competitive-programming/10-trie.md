# Trie (Prefix Tree) Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Trie Pattern](./README.md) > Question 10

---

## Pattern Overview

Trie (prefix tree) efficiently stores and searches strings by sharing common prefixes. Each node represents a character, paths from root represent strings.

## Mental Model

```
Words: ["cat", "car", "dog"]

      root
     /    \
    c      d
    |      |
    a      o
   / \     |
  t   r    g
  
Search "ca": O(2) instead of O(n×m)
```

**Key Insight**: Perfect for prefix-based operations and autocomplete.

## When to Apply

| Problem Type | Use Case |
|--------------|----------|
| Prefix search | "Find all words starting with 'pre'" |
| Autocomplete | "Suggest completions" |
| Word search | "Does word exist in dictionary?" |
| Longest common prefix | "Find common prefix of all words" |
| Replace words | "Replace with shortest root" |

## Short Snippets

### Basic Trie Implementation
```java
class TrieNode {
    TrieNode[] children = new TrieNode[26];
    boolean isEndOfWord = false;
}

class Trie {
    TrieNode root = new TrieNode();
    
    void insert(String word) {
        TrieNode node = root;
        for (char c : word.toCharArray()) {
            int idx = c - 'a';
            if (node.children[idx] == null) {
                node.children[idx] = new TrieNode();
            }
            node = node.children[idx];
        }
        node.isEndOfWord = true;
    }
    
    boolean search(String word) {
        TrieNode node = root;
        for (char c : word.toCharArray()) {
            int idx = c - 'a';
            if (node.children[idx] == null) return false;
            node = node.children[idx];
        }
        return node.isEndOfWord;
    }
    
    boolean startsWith(String prefix) {
        TrieNode node = root;
        for (char c : prefix.toCharArray()) {
            int idx = c - 'a';
            if (node.children[idx] == null) return false;
            node = node.children[idx];
        }
        return true;
    }
}
```

### Word Search II (Backtracking + Trie)
```java
List<String> findWords(char[][] board, String[] words) {
    Trie trie = new Trie();
    for (String word : words) trie.insert(word);
    
    Set<String> result = new HashSet<>();
    for (int i = 0; i < board.length; i++) {
        for (int j = 0; j < board[0].length; j++) {
            dfs(board, i, j, trie.root, "", result);
        }
    }
    return new ArrayList<>(result);
}

void dfs(char[][] board, int i, int j, TrieNode node, String word, Set<String> result) {
    if (i < 0 || i >= board.length || j < 0 || j >= board[0].length 
        || board[i][j] == '#') return;
    
    char c = board[i][j];
    int idx = c - 'a';
    if (node.children[idx] == null) return;
    
    node = node.children[idx];
    word += c;
    if (node.isEndOfWord) result.add(word);
    
    board[i][j] = '#';  // mark visited
    dfs(board, i+1, j, node, word, result);
    dfs(board, i-1, j, node, word, result);
    dfs(board, i, j+1, node, word, result);
    dfs(board, i, j-1, node, word, result);
    board[i][j] = c;  // backtrack
}
```

### Replace Words (Shortest Root)
```java
String replaceWords(List<String> roots, String sentence) {
    Trie trie = new Trie();
    for (String root : roots) trie.insert(root);
    
    String[] words = sentence.split(" ");
    for (int i = 0; i < words.length; i++) {
        words[i] = findShortestRoot(trie, words[i]);
    }
    return String.join(" ", words);
}

String findShortestRoot(Trie trie, String word) {
    TrieNode node = trie.root;
    StringBuilder prefix = new StringBuilder();
    
    for (char c : word.toCharArray()) {
        prefix.append(c);
        int idx = c - 'a';
        if (node.children[idx] == null) break;
        node = node.children[idx];
        if (node.isEndOfWord) return prefix.toString();
    }
    return word;
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | High | Autocomplete, search suggestions |
| **Meta** | Medium | Typeahead and search features |
| **Amazon** | Medium | Product search scenarios |
| **Microsoft** | Medium | Office autocomplete features |
| **Netflix** | Low | Less emphasis on trie |

## Interview Tips

- **Space tradeoff**: Trie uses more space but faster search
- **26 vs HashMap**: Use array for lowercase a-z, HashMap for general
- **Delete operation**: Mark isEndOfWord=false, optionally prune
- **Follow-ups**: "How to handle wildcards?" → Use DFS with branches

---

**Difficulty**: 🟠 Senior  
**Google Frequency**: High  
**Last Updated**: 2026