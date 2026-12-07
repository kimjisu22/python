num_list=['11','22','33']
outfile = open('numbers.txt', 'w')
for num in num_list:
    outfile.writelines(num+'\n')
outfile.close()