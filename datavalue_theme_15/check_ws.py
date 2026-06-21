import frappe
def run():
    names = ['ERPNext Settings', 'Riyal System Settings', 'Riyal Settings', 'ERPNext Integrations', 'Riyal System Integrations', 'Riyal Integrations']
    docs = frappe.get_all('Workspace', filters={'name': ('in', names)})
    for d in docs:
        doc = frappe.get_doc('Workspace', d.name)
        print(f"--- {d.name} ---")
        print(f"title: {doc.title}, label: {doc.label}, module: {doc.module}")
        print(f"is_standard: {getattr(doc, 'is_standard', 'N/A')}")
        print(f"custom: {getattr(doc, 'custom', 'N/A')}")
