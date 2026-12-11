from openpyxl import Workbook

wb= Workbook()
ws=wb.active
ws.title="student_records"

print(wb.active)
print(wb.sheetnames)

srecords=wb['student_records']

srecords.append(["reg","name","mark"])
srecords.append([101,"Ramesh",50000])
srecords.append([102,"Suresh",60000])

wb.save("student.xlsx")

