#File Handling

open("filename", "mode")
#filename: The name or path of the file.
#mode: What you want to do with the file.

file = open("Batch.txt", "r") - #Read Mode

# Mode   Meaning   What happens?
#"r"	 Read	   Opens an existing file to read its contents.
#"w"	 Write	   Creates a file if it doesn't exist. If it exists, its old content is erased.
#"a"	 Append    Adds new content at the end without deleting existing content.
#"x"	 Create    Creates a new file. If the file already exists, it gives an error.

file = open("Batch.txt", "w")
file.write("Muzakir")
file.write("\nAshwaq")
file.close()

with open("Batch.txt", "w") as file:
    file.write("Shahzad\n")
    file.write("Ashwaq\n")
    file.write("Zeeshan\n")

print("File created successfully!")

#read
#read() reads the entire file and returns its contents as a string.
with open("Batch.txt", "r") as file:
    content = file.read()

print(content)

#Read one line — readline()
with open("Batch.txt", "r") as file:
    print(file.readline())
    print(file.readline())

#Read all lines into a list — readlines()
with open("Batch.txt", "r") as file:
    print(file.readlines())


#Append data — "a"
#Adds new data to the end of a file without removing 
# existing contents.

with open("Batch.txt", "a") as file:
    file.write("Rahil\n")
print("New student added!")

#Write multiple lines at once — writelines()

sun = ["Muzakir\n", "Anju\n", "Sazia\n"]
with open("Batch.txt", "w") as file:
    file.writelines(sun)
print("All names written!")

#Create a new file only — "x"
with open("courses.txt", "w") as file:
    file.write("AI\n")
    file.write("Cyber\n")
print("New file created!")