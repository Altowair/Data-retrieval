from parta import create_index, all_docs
import time

def boolean_search(qury, the_index): 
    qury = str(qury).strip().lower() 
   
    or_parts = qury.split(" ") #ally benhm msafat yf9lhm

    res_list = [] 
    for t in or_parts:
        if '&' not in t: 
            if t in the_index: 
                res_list.append(the_index[t])
        else:
            and_parts = t.split('&') #
            temp_set = set(the_index.get(and_parts[0], [])) 
            for next_t in and_parts[1:]: 
                temp_set.intersection_update(the_index.get(next_t, [])) 
            res_list.append(list(temp_set)) 

    final_res = set() 
    for d_list in res_list:
        final_res.update(d_list)

    return sorted(list(final_res)) #sorted? leh


# Experiment, faisal

print("create index from news dataset")
start_t1 = time.time() #t1 for index, t2 for search time.
main_index = create_index(all_docs) 
end_t1 = time.time() 
print(f"index finished in {(end_t1 - start_t1) * 1000:.2f} microsecond") 



test_queries = [
    "woman&saudi airline",
    "american&airlines",
    "black&white birdwatcher",
    "lawsuit&employer americans",
    "carolina reaper"
]

print("\n search queries")
for qu in test_queries:
    start_t2 = time.time()
    found_docs = boolean_search(qu, main_index)
    end_t2 = time.time() 

    time_taken = (end_t2 - start_t2) * 10**6
    
    print(f"query: '{qu}'") # q
    print(f"number of results: {len(found_docs)}") 
    print(f"time taken {time_taken:.2f} microsecond")
    #print(f"Results: {found_docs}\n") #remove comment, for testing it on small set
    print("---------------------")