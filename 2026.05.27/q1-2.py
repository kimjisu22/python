infile=open("C:/Users/AI-00/Desktop/text.txt","r")
lines=infile.readlines()
print(lines)
for line in lines:
    print(line)
infile.close()