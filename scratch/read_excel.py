import sys
sys.stdout.reconfigure(encoding='utf-8')
import openpyxl
import os

excel_path = r"d:\MONHOC\THUC_TAP_TOT_NGHIEP\MedEquip3\MedEquip\Test case form đk.xlsx"
out_path = r"d:\MONHOC\THUC_TAP_TOT_NGHIEP\MedEquip3\MedEquip\scratch\all_registration_test_cases.txt"

wb = openpyxl.load_workbook(excel_path, data_only=True)

with open(out_path, "w", encoding="utf-8") as f:
    for name in wb.sheetnames:
        f.write("="*80 + "\n")
        f.write(f"SHEET: {name}\n")
        f.write("="*80 + "\n")
        
        sheet = wb[name]
        for r in range(1, sheet.max_row + 1):
            row_vals = [sheet.cell(row=r, column=c).value for c in range(1, sheet.max_column + 1)]
            # Check if any cell in this row contains "TC-REG"
            has_tc_reg = False
            for v in row_vals:
                if v and isinstance(v, str) and "TC-REG" in v:
                    has_tc_reg = True
                    break
            if has_tc_reg:
                f.write(f"Row {r:03d}: {row_vals}\n")
                f.write("-" * 80 + "\n")

print("Finished searching all sheets for TC-REG.")
