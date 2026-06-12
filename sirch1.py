import re
import difflib
def debug_search_from_file(): # to check function work
    filename = input("[DEBUG PURPOSE] Enter a file name: ")
    debug_result = search_from_file(filename)
    print(debug_result)

def debug_sug_search(): #just debugging
    filename = input("[DEBUG PURPOSE] Enter a file name: ")
    input_debug = input("Enter 1 word:")
    debug_result = suggestion_search(filename, input_debug)
    print(debug_result)
    

def suggestion_search(filename3, input1):  #searches name + surname - phone number is exception
     #used in search_from_file. But use if needed in other places
    #returns empty list if nothing found. Else: list with tuple elements. Look at return format
    print("Under construction! Enable only for debug purpose")
    ''' OLD IDEA
    sname_help = search[:2] + ".*[/]" #gonna be remade into strict match, and this line moved into suggestions.
    sname = re.findall(sname_help, line)
    
    '''
    #string comparsment:
    sug_result = [] #returned
    input_split = input1.split()
    elem_count = 0 #used in loop lower
    for element in input_split:
        if element.find("+") != -1 or element.isnumeric() == True:
            input_split.pop(elem_count)
            elem_count += 1
    if input_split == []: ##if nothing to search
        return input_split
    try:#handling for file not found
        with open(filename3, 'r') as sughand:
            line_num = 0
            for line in sughand:
                line_num +=1
                compare_list_sug = line.split('/') #PORÓWNYWANY element z input. Zmienia sięco pętlę
                similarity_level = [0,0] #format: name/surname (number comparsment is not included)
                for variant in compare_list_sug:
                    #this line under gives 0 to 1(float) ratio. Then I * it on 100
                    similarity_level[0] = (difflib.SequenceMatcher(None, input_split[0], compare_list_sug[1]).ratio())*100
                    similarity_level[1] = (difflib.SequenceMatcher(None, input_split[1], compare_list_sug[2]).ratio()) * 100


                #result interpretation:
                if (similarity_level[0]>=70 and similarity_level[1]>=40) or similarity_level[1]>=70:
                    sug_result.append((line, line_num))
                else: 
                    continue
    except FileNotFoundError:
        print("File was not found. Please, check name and try again" )
        sug_result = None
    return sug_result



#if errror occures or user haven't found needed result function sends None value
#if sucess - returns STRING contact in format "phone_number/Name/Surname"
def search_from_file(filenamy):
    try:
        with open(filenamy, "r") as searchand:
            result_list = [] #Keeps tuples(line, line_number)
            line_number = 0 #count purpose
            search = input("Enter a Name/Surname or phone number: ")
            search_split = search.split() # for Name/Surname search
            phone_num_input = re.findall(r"([0-9].*[0-9])", search) # checks for number appearance
            
            for line in searchand:
                line_number += 1
                phone_match = False
                name_match = False
                
                # Check for phone number match
                if phone_num_input != []:
                    phone_num = re.findall(r"([0-9].*[0-9])", line)
                    if phone_num_input == phone_num:
                        phone_match = True
                
                # Check for name/surname match
                line_split = line.split("/")
                for i, word in enumerate(line_split):
                    if word.find("+") == -1 and not word.isnumeric():
                        for search_word in search_split:
                            if search_word.find("+") == -1 and not search_word.isnumeric():
                                if word == search_word:
                                    name_match = True
                
                # Add to results if either phone or name matched
                if phone_match or name_match:
                    if (line, line_number) not in result_list:
                        result_list.append((line, line_number))

                    #I could do it simpler... but ok. At least I excercised with re module
                    #I should make
                    
        if result_list == []: #no result
            suggestion_list = suggestion_search(filenamy, search)
            if suggestion_list != []:
                print("No results were found, but maybe you mean:")
                count_contact = 1
                for contact in suggestion_list:
                    print(f"{count_contact}.) {contact[0]}, line {contact[1]}")
                    count_contact +=1
                opt_sug = int(input("Enter a number of good option. If no match, enter 0\nYour option:"))
                if opt_sug == 0:
                    result = None
                elif opt_sug > 0:
                    result = suggestion_list[opt_sug][0]
                else:
                    print("Please, enter an intiger!")
                    result = None
            else:
                print("No result found. Please try again.")
                result = None
        elif len(result_list)>1: #moer than one result. User choose only one or says "None"
            print("Few results were found:")
            line_number_result = 0
            for contact in result_list:
                print(f"{line_number_result+1}.) line number:{result_list[line_number_result][1]} | {result_list[line_number_result][0]}")
                line_number_result += 1
            try:
                option = int(input("Choose option(only number)[that 1.), 2.)...]\nEnter 0 if nothing matches\n Your option:"))
                if option == 0:
                    result = None
                else:
                    result = result_list[option-1]
            except ValueError or IndexError: 
                print("Something went wrong. Please try again.")
                result = None
        elif len(result_list) == 1: #one result
            print("Result found:")
            print(f"Line in file:{result_list[0][1]} | {result_list[0][0]}")
            result = result_list[0]
        
    except FileNotFoundError:
        print("Such file doesn't existst. Try again.")
        result = None
     

    return result

def clear_from_duplicates(filename2):
    with open(filename2, "r") as duphand:
        sorted = set(duphand.readlines())

    with open(filename2, "w") as duphand:
        for contacts in sorted:
            duphand.write(contacts)

    print(sorted)#FOR DEBUG PURPOSES ONLY. REMOVE




