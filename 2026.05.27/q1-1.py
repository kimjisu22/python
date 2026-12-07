infile=open("C:/Users/AI-00/Desktop/text.txt", "r")
line = infile.readline()
while line != "":
    print(line)
    line = infile.readline()

infile.close()