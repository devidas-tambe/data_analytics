import openpyxl

wb = openpyxl.load_workbook("Book.xlsx")

# for i in wb:
#     print(i.title)

sheet = wb.active

# for row in sheet.iter_rows(values_only=True):
#     print(row)


sheet.append([121, "Sita", "DB", 60000])
sheet.append([122, "Gita", "DA", 70000])

wb.save("book.xlsx")

for row in sheet.iter_rows(values_only=True):
    print(row)