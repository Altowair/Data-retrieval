from newssc import create_index
import json


def boolean_search(query, index):

    # Step 1: Preprocess the query
    query = str(query).strip().lower()


    # Step 2: Split by spaces (OR operations)

    split_query = query.split(" ")  ## ['IPad&samsung', 'galaxy', 'apple']

    # Step 3: Process each term (handle AND if present)
    res = []
    for i in split_query:
        if '&' not in i:
            if i in index: 
                res.append(index[i])
        else:
            split_and = i.split('&')
            result = set(index.get(split_and[0], []))
            for j in split_and[1:]:
                result = result & set(index.get(j, []))
            res.append(list(result))
                
        
    
    # Step 4: Combine all results
    final_res = []
    for i in res:
        for item in i:
            if item not in final_res:
                final_res.append(item)##[0, 3, 1, 4, 2, 5]

    # Step 5: Return sorted list.

    return sorted(final_res)




##ind = {
##  "apple": [0, 2, 5],      # "apple" appears in documents 0, 2, and 5
##  "ipad": [0, 3],          # "ipad" appears in documents 0 and 3
##  "samsung": [1, 4],       # "samsung" appears in documents 1 and 4
##  "tv": [1, 2, 5]          # "tv" appears in documents 1, 2, and 5
##}

corpus = []
with open('news.json', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line:
            data = json.loads(line)
            text = data['headline'] + " " + data['short_description']
            corpus.append(text)

print(boolean_search("sau", index = create_index(corpus)))


