import frappe

def run():
    frappe.flags.in_patch = True
    terms = {
        "ERPNext": "Riyal System",
        "ERPNext Settings": "Riyal System Settings",
        "ERPNext Integrations": "Riyal System Integrations",
        "About ERPNext": "About Riyal System",
        "ERPNext Integrations Workspace": "Riyal System Integrations Workspace",
        "ERPNext Setting": "Riyal System Setting",
        "ERPNext Integration": "Riyal System Integration",
        "Powered by ERPNext": "Powered by Riyal System",
    }

    for lang in ["en", "ar"]:
        for source, target in terms.items():
            try:
                exists = frappe.db.exists("Translation", {"language": lang, "source_text": source})
                if not exists:
                    doc = frappe.new_doc("Translation")
                    doc.language = lang
                    doc.source_text = source
                    doc.translated_text = target
                    doc.insert(ignore_permissions=True)
                else:
                    doc = frappe.get_doc("Translation", exists)
                    doc.translated_text = target
                    doc.save(ignore_permissions=True)
            except Exception as e:
                print(f"Error {lang} {source}: {e}")

    frappe.db.commit()
    print("Translations committed successfully")
