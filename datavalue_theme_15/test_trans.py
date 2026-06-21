import frappe

def run():
    print("Testing Translations for 'ERPNext Settings'")
    en_trans = frappe._("ERPNext Settings", "en")
    print(f"EN: {en_trans}")
    
    ar_trans = frappe._("ERPNext Settings", "ar")
    print(f"AR: {ar_trans}")

    print("Testing Translations for 'ERPNext Integrations Workspace'")
    en_workspace = frappe._("ERPNext Integrations Workspace", "en")
    print(f"EN (Workspace): {en_workspace}")
