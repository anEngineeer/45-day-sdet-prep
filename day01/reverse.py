"""
Reverse a string program
"""

#Examples Prateek --> keetarP [without slicing]

#Steps -
#create an empty string to store the reverse results in further steps
#then start the loop and try to capture the end of string and store end character in empty string we created in previous step
#Keep looping in reverse directioon and keep storing the new reverse characters in that empty string , after each loop that empty string becomes and string storing in reverse direction until loop ends
#return the same string as its an reversed string now

#Time and Space Complex---> 
#Time = O(n)
#Space = O(n)
def reverse_string(text):
    result=""
    for i in range(len(text)-1, -1, -1):
        result = result+text[i]
    return result

assert reverse_string("Prateek") == "keetarP"