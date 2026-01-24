# Day 12 (01/12/2025): Sachin sir - File handling

# file = open("Day 12\\note.txt", "r")
# word = file.read(10) # read first 10 characters
# print(word)
# lines = file.read() # read the rest of the file
# print(lines)
# lines = file.tell() # tells the current position of the cursor
# print(lines)
# file.close()

import pickle
import os

# file_path = os.path.join("Day 12", "note.binary") # create file path and name
# file = open(file_path, "wb") # open file in write binary mode also creates the file

# dict1 = {'name': 'Sameer', 'profession': 'student', 'Course': 'AI', 'Fee': 7100} 
# pickle.dump(dict1, file) # serialize dict1 and write to file
# file.close()
# print("File name :", file.name)

# file_rb = open('Day 12\\note.binary', 'rb')
# dict1 = pickle.load(file_rb)
# print(dict1)
# print("Item 1 is :", dict1['name'])

# os.mkdir("Day 12\\New_Folder") # make new directory