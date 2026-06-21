import frappe

def run():
    # 3. Delete the duplicated / messy ones FIRST to avoid label collisions
    to_delete = ["Riyal Integrations", "Riyal Settings", "Riyal System Integrations", "ERPNext Settings"]
    for w in to_delete:
        if frappe.db.exists("Workspace", w):
            frappe.delete_doc("Workspace", w, ignore_permissions=True, force=True)
            print(f"Deleted duplicate: {w}")

    # 1. Update the actual standard "ERPNext Integrations"
    if frappe.db.exists("Workspace", "ERPNext Integrations"):
        frappe.db.set_value("Workspace", "ERPNext Integrations", {
            "title": "Riyal System Integrations",
            "label": "Riyal System Integrations"
        })
        print("Updated 'ERPNext Integrations'")

    # 2. Update the "Riyal System Settings" (which used to be ERPNext Settings)
    if frappe.db.exists("Workspace", "Riyal System Settings"):
        frappe.db.set_value("Workspace", "Riyal System Settings", {
            "title": "Riyal System Settings",
            "label": "Riyal System Settings"
        })
        print("Updated 'Riyal System Settings'")

    frappe.db.commit()
    print("Done cleaning up workspaces!")
