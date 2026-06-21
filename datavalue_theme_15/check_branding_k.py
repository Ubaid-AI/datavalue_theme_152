import frappe
def run():
    ws = frappe.get_single("Website Settings")
    print(f"brand_html: {ws.brand_html}")
    print(f"app_logo: {ws.app_logo}")
    print(f"favicon: {ws.favicon}")
    print(f"title_prefix: {ws.title_prefix}")
    
    ws_theme = frappe.db.get_value("Website Theme", {"theme": "datavalue_theme_15", "custom": 0}, "name")
    print(f"theme: {ws_theme}")
