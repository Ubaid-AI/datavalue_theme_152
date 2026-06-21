import frappe
def run():
    trans = frappe.get_all("Translation", filters={"source_text": ["like", "%ERPNext%"]}, fields=["language", "source_text", "translated_text"])
    for t in trans:
        print(f"[{t.language}] {t.source_text} -> {t.translated_text}")
