import json
import re

def create_index(corpus):
    index = {}
    for doc_id, document in enumerate(corpus):
        # Remove punctuation and convert to lowercase
        cleaned = re.sub(r'[^a-zA-Z0-9\s]', '', document.lower())
        words = cleaned.split()
        for word in set(words):
            if word not in index:
                index[word] = []
            if doc_id not in index[word]:
                index[word].append(doc_id)
    return index

# Load corpus from JSON file
corpus = []
with open('news.json', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line:
            data = json.loads(line)
            text = data['headline'] + " " + data['short_description']
            corpus.append(text)

# Create the inverted index
index = create_index(corpus)

# Print the index
#for word in list(index.keys()):
#    print(f"{word}: {index[word]}")

