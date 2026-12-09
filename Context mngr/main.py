# import csv
# import os
#
# J = "j.txt"
# P = "p.csv"
# FP = "fp.csv"
# C = "c.csv"
#
#
# def journal():
#     with open(J, "a", encoding="utf-8") as f:
#         while True:
#             text = input( (exit): )
#             if text == "exit":
#                 break
#             f.write(text + "\n")
#
#
# def filter_products():
#     while True:
#         try:
#             min_p = float(input("Minimal Price: "))
#             break
#         except ValueError:
#             print("Enter a number")
#
#     with open(P, "r", encoding="utf-8", newline="") as f:
#         r = csv.DictReader(f)
#         cols = r.fieldnames
#         rows = [row for row in r if float(row["price"]) > min_p]
#
#     with open(FP, "w", encoding="utf-8", newline="") as f:
#         w = csv.DictWriter(f, fieldnames=cols)
#         w.writeheader()
#         w.writerows(rows)
#
#
# def load_contacts():
#     if not os.path.exists(C):
#         with open(C, "w", encoding="utf-8", newline="") as f:
#             csv.DictWriter(f, fieldnames=["name", "phone", "email"]).writeheader()
#     with open(C, "r", encoding="utf-8", newline="") as f:
#         return list(csv.DictReader(f))
#
#
# def save_contacts(rows):
#     with open(C, "w", encoding="utf-8", newline="") as f:
#         w = csv.DictWriter(f, fieldnames=["name", "phone", "email"])
#         w.writeheader()
#         w.writerows(rows)
#
#
# def contacts_menu():
#     while True:
#         print("\n1. See\n2. Add\n3. Search\n4. Delete\n5. Go back")
#         ch = input("Choice: ").strip()
#
#         if ch == "1":
#             for c in load_contacts():
#                 print(c["name"], c["phone"], c["email"])
#         elif ch == "2":
#             name = input("Name: ").strip()
#             phone = input("Phone: ").strip()
#             email = input("Gmail: ").strip()
#             rows = load_contacts()
#             rows.append({"name": name, "phone": phone, "email": email})
#             save_contacts(rows)
#         elif ch == "3":
#             name = input("name: ").strip().lower()
#             found = [c for c in load_contacts() if c["name"].lower() == name]
#             if not found:
#                 print("Could not find")
#             for c in found:
#                 print(c["name"], c["phone"], c["email"])
#         elif ch == "4":
#             name = input("Name: ").strip().lower()
#             rows = load_contacts()
#             new_rows = [c for c in rows if c["name"].lower() != name]
#             if len(new_rows) == len(rows):
#                 print("Could not find")
#             else:
#                 save_contacts(new_rows)
#                 print("Deleted")
#         elif ch == "5":
#             break
#         else:
#             print("Wrong")
#
#
# while True:
#     print("\n1. Journal\n2. Price Filter\n3. Contaect\n4. ")
#     ans = input("Choose: ").strip()
#     if ans == "1":
#         journal()
#     elif ans == "2":
#         filter_products()
#     elif ans == "3":
#         contacts_menu()
#     elif ans == "4":
#         break
#     else:
#         print("wrong")