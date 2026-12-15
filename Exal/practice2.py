import openpyxl
wb = openpyxl.load_workbook("Book.xlsx")
print(wb)

sheet=wb.active
data = list(sheet.iter_rows(values_only=True))

for i in data:
    print(i)

print("--------------------------")

sheet.title="student_records"
print(sheet.title)

