import json
import re

def create_index(all_docs):
    my_dic = {} #after index
    total_num = len(all_docs) #total lines in json
    print(f"start building index for {total_num} document ") 
    
    for doc_num, doc in enumerate(all_docs): 
        #skip , number of finished lines to check only. if it is stuck or not
        if (doc_num + 1) % 10000 == 0: 
            print(f"  Processed {doc_num + 1} / {total_num} documents") 
        
        clean_doc = re.sub(r'[^a-zA-Z0-9\s]', '', doc.lower()) #lower case
        wrd_list = clean_doc.split()
        for w in set(wrd_list): 
            if w not in my_dic: #handle duplicated , word not in index
                my_dic[w] = [] 
            if doc_num not in my_dic[w]: 
                my_dic[w].append(doc_num) 
                
    print("indexing finish")
    return my_dic 

all_docs = [] 
with open('news.json', 'r', encoding='utf-8') as file_h: # f
    for ln in file_h: #line in f
        ln = ln.strip() 
        if ln:
            jsn_data = json.loads(ln) 
            txt = jsn_data['headline'] + " " + jsn_data['short_description'] #we want to get words from headline and short descripition
            all_docs.append(txt)