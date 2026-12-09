# import csv
# import os
#
# J_FILE = "j.txt"
# P_FILE = "p.csv"
# FP_FILE = "fp.csv"
# C_FILE = "c.csv"
#
#
# def journal():
#     with open(J_FILE, "a", encoding="utf-8") as f:
#         while True:
#             text = input("ჩანაწერი (exit): ")
#             if text == "exit":
#                 break
#             f.write(text + "\n")
#
#
# def filter_products():
#     while True:
#         try:
#             min_p = float(input("მინ. ფასი: "))
#             break
#         except ValueError:
#             print("რიცხვი შეიყვანე!")
#
#     with open(P_FILE, "r", encoding="utf-8", newline="") as f:
#         r = csv.DictReader(f)
#         cols = r.fieldnames
#         rows = [row for row in r if float(row["price"]) > min_p]
#
#     with open(FP_FILE, "w", encoding="utf-8", newline="") as f:
#         w = csv.DictWriter(f, fieldnames=cols)
#         w.writeheader()
#         w.writerows(rows)
#
#
# def load_contacts():
#     if not os.path.exists(C_FILE):
#         with open(C_FILE, "w", encoding="utf-8", newline="") as f:
#             csv.DictWriter(f, fieldnames=["name", "phone", "email"]).writeheader()
#     with open(C_FILE, "r", encoding="utf-8", newline="") as f:
#         return list(csv.DictReader(f))
#
#
# def save_contacts(rows):
#     with open(C_FILE, "w", encoding="utf-8", newline="") as f:
#         w = csv.DictWriter(f, fieldnames=["name", "phone", "email"])
#         w.writeheader()
#         w.writerows(rows)
#
#
# def contacts_menu():
#     while True:
#         print("\n1. ნახვა\n2. დამატება\n3. ძებნა\n4. წაშლა\n5. უკან")
#         ch = input("არჩევანი: ").strip()
#
#         if ch == "1":
#             for c in load_contacts():
#                 print(c["name"], c["phone"], c["email"])
#         elif ch == "2":
#             name = input("სახელი: ").strip()
#             phone = input("ტელ: ").strip()
#             email = input("მეილი: ").strip()
#             rows = load_contacts()
#             rows.append({"name": name, "phone": phone, "email": email})
#             save_contacts(rows)
#         elif ch == "3":
#             name = input("სახელი: ").strip().lower()
#             found = [c for c in load_contacts() if c["name"].lower() == name]
#             if not found:
#                 print("ვერ მოიძებნა")
#             for c in found:
#                 print(c["name"], c["phone"], c["email"])
#         elif ch == "4":
#             name = input("სახელი: ").strip().lower()
#             rows = load_contacts()
#             new_rows = [c for c in rows if c["name"].lower() != name]
#             if len(new_rows) == len(rows):
#                 print("ვერ მოიძებნა")
#             else:
#                 save_contacts(new_rows)
#                 print("წაიშალა")
#         elif ch == "5":
#             break
#         else:
#             print("არასწორია")
#
#
# while True:
#     print("\n1. ჟურნალი\n2. ფასის ფილტრი\n3. კონტაქტები\n4. გასვლა")
#     ans = input("აირჩიე: ").strip()
#     if ans == "1":
#         journal()
#     elif ans == "2":
#         filter_products()
#     elif ans == "3":
#         contacts_menu()
#     elif ans == "4":
#         break
#     else:
#         print("არასწორი არჩევანი")