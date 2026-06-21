import frappe

def after_install():
	_patch_branding()
	_patch_workspace_titles()
	_patch_translations()


def _patch_workspace_titles():
	"""
	Directly rename ERPNext workspace titles and labels in the DB.
	Frappe serves sidebar workspace names directly from the DB record title/label,
	not from the translation engine, so we must update them here.
	"""
	try:
		renames = {
			"ERPNext Integrations": "Riyal System Integrations",
			"ERPNext Settings": "Riyal System Settings",
		}
		for old_name, new_name in renames.items():
			if frappe.db.exists("Workspace", old_name):
				# update without rename to keep the doc name (primary key) stable
				frappe.db.set_value(
					"Workspace", old_name,
					{
						"title": new_name,
						"label": new_name,
					},
					update_modified=False,
				)
		frappe.db.commit()
	except Exception as e:
		frappe.log_error(title="Datavalue Theme workspace patch", message=str(e))

def _patch_translations():
	"""
	Injects "ERPNext" -> "Riyal System" into the Custom Translation database.
	This ensures workspaces, sidebars, doctypes, and search results natively map the term.
	"""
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
		"Frappe": "Riyal System",
		"Powered by Frappe": "Powered by Riyal System",
		"Built on Frappe": "Built on Riyal System",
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
				frappe.log_error(title="Datavalue Theme Translation Patch", message=f"{lang} / {source}: {e}")

	frappe.db.commit()
	# Clear translation cache so changes take effect without restart
	try:
		frappe.cache().delete_key("lang_user_translations")
		frappe.cache().delete_key("translation_assets")
	except Exception:
		pass

def _patch_branding():
	"""
	Idempotently set System Settings and Website Settings to 'Riyal System' branding.
	Only overwrites values that are blank or still contain 'ERPNext'/'Frappe' defaults,
	so re-running after_install() is safe.
	"""
	try:
		# ── System Settings: browser tab title ──────────────────────────────
		ss = frappe.get_single("System Settings")
		_erpnext_defaults = {None, "", "ERPNext", "Frappe", "Frappe Framework"}
		if getattr(ss, "system_name", None) in _erpnext_defaults:
			ss.system_name = "Riyal System"
			ss.save(ignore_permissions=True)

		# ── Website Settings: login/web brand ───────────────────────────────
		ws = frappe.get_single("Website Settings")

		# brand_html: shown on login page and web navbar
		if not ws.brand_html or "ERPNext" in (ws.brand_html or "") or "Frappe" in (ws.brand_html or ""):
			ws.brand_html = "<strong>Riyal System</strong>"

		# app_logo: shown in web portal navbar
		if not ws.app_logo or "erpnext" in (ws.app_logo or "").lower():
			ws.app_logo = "/assets/datavalue_theme_15/images/riyal-system-logo.svg"

		# favicon
		if not ws.favicon or "erpnext" in (ws.favicon or "").lower():
			ws.favicon = "/assets/datavalue_theme_15/images/riyal-favicon.ico"

		# title prefix for browser tab (e.g. "Riyal System – Sales Invoice")
		if not ws.title_prefix or "ERPNext" in (ws.title_prefix or "") or "Frappe" in (ws.title_prefix or ""):
			ws.title_prefix = "Riyal System"

		# copyright shown in web portal footer
		_copyright_defaults = {None, "", "Frappe Technologies Pvt. Ltd.", "ERPNext", "Frappe"}
		if getattr(ws, "copyright", None) in _copyright_defaults or "ERPNext" in (getattr(ws, "copyright", "") or "") or "Frappe" in (getattr(ws, "copyright", "") or ""):
			try:
				ws.copyright = "Riyal System"
			except Exception:
				pass  # field may not exist in all Frappe versions

		ws.save(ignore_permissions=True)
		frappe.db.commit()

	except Exception as e:
		frappe.log_error(title="Datavalue Theme branding patch", message=str(e))
