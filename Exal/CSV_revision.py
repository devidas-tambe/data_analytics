import csv
# f= open("student.csv","r")
# reader=csv.reader(f)
# for i in reader:
#     print(i)


# dreader=csv.DictReader(f)
# for i in dreader:
#     print(i)

f=open("student.csv","a")
addstd=csv.writer(f)
addstd.writerow([104,"Ravi","DA",50000])