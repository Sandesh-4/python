# STEP 1 - WRITE - create a file and save data
file = open("mydata.txt", "w")
file.write("My name is Sandesh\n")
file.write("I am learning Python\n")
file.write("I will be a developer\n")
file.close()
print("File saved!")

# STEP 2 - READ - open the file and read data
file = open("mydata.txt", "r")
content = file.read()
file.close()
print(content)