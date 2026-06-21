import frappe
def run():
    k_lang = frappe.db.get_single_value("System Settings", "language")
    print(f"kareemhotel language: {k_lang}")
