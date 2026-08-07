my_para = input("Enter your paragraph: ") 

def para_count(my_para): 
    my_list = my_para.split() 
    my_dict = {} 
    
    for word in my_list: 
        if word in my_dict: 
            my_dict[word] += 1 
        else: 
            my_dict[word] = 1 
            
    # These calculations must be indented so they stay INSIDE the function
    total_words = len(my_list) 
    unique_words = len(my_dict) 
    longest_word = max(my_list, key=len) 
    shortest_word = min(my_list, key=len)
    
    # Now we return all four calculated values at the end of the function
    return total_words, unique_words, longest_word, shortest_word

# Outside the function: catch the four outputs and print them
total, unique, longest, shortest = para_count(my_para)

print("Total words:", total)
print("Unique words:", unique)
print("Longest word:", longest)
print("Shortest word:", shortest)
my_para = input("Enter your paragraph: ") 

def para_count(my_para): 
    my_list = my_para.split() 
    my_dict = {} 
    
    for word in my_list: 
        if word in my_dict: 
            my_dict[word] += 1 
        else: 
            my_dict[word] = 1 
            
    # These calculations must be indented so they stay INSIDE the function
    total_words = len(my_list) 
    unique_words = len(my_dict) 
    longest_word = max(my_list, key=len) 
    shortest_word = min(my_list, key=len)
    
    # Now we return all four calculated values at the end of the function
    return total_words, unique_words, longest_word, shortest_word

# Outside the function: catch the four outputs and print them
total, unique, longest, shortest = para_count(my_para)

print("Total words:", total)
print("Unique words:", unique)
print("Longest word:", longest)
print("Shortest word:", shortest)
