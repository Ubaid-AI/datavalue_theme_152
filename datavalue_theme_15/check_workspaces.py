import frappe
def run():
    # check if riyal_app is installed (different code path)
    apps = frappe.get_installed_apps()
    print(f"Apps: {apps}")
    
    # Check ERPNext workspace names
    wss = frappe.get_all("Workspace", filters={"title": ["like", "%ERPNext%"]}, fields=["name","title","label","module"])
    print(f"ERPNext workspaces: {wss}")
    
    # Check if anything has been custom renamed
    wss = frappe.get_all("Workspace", filters={"title": ["like", "%Riyal%"]}, fields=["name","title","label","module"])
    print(f"Riyal workspaces: {wss}")
    
    # Check sidebar items
    wss_all = frappe.get_all("Workspace", fields=["name","title","label","module"], limit=50)
    for w in wss_all:
        print(f"  WS: {w.name} | title: {w.title} | label: {w.label}")
