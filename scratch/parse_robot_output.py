import sys
sys.stdout.reconfigure(encoding='utf-8')
import xml.etree.ElementTree as ET
import os

xml_path = r"d:\MONHOC\THUC_TAP_TOT_NGHIEP\MedEquip3\MedEquip\robot_register\output.xml"
if not os.path.exists(xml_path):
    print("output.xml does not exist yet.")
    exit(0)

tree = ET.parse(xml_path)
root = tree.getroot()

print("="*60)
print("PARSING ROBOT FRAMEWORK OUTPUT")
print("="*60)

for test in root.findall(".//test"):
    name = test.get("name")
    status_elem = test.find("status")
    status = status_elem.get("status") if status_elem is not None else "UNKNOWN"
    message = status_elem.text if status_elem is not None else ""
    
    print(f"Test Case: {name}")
    print(f"Status: {status}")
    if message:
        print(f"Message: {message.strip()}")
    print("-" * 60)
