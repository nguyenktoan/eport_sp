import codecs
with codecs.open('d:/edo_extractor_pro/gui/app_window.py', 'r', 'utf-8') as f:
    text = f.read()

text = text.replace(
    'FCAP  = ctk.CTkFont(family="Segoe UI", size=11, weight="bold")',
    'FCAP  = lambda: ctk.CTkFont(family="Segoe UI", size=11, weight="bold")'
)
text = text.replace('font=FCAP,', 'font=FCAP(),')

with codecs.open('d:/edo_extractor_pro/gui/app_window.py', 'w', 'utf-8') as f:
    f.write(text)
print("Replaced FCAP instances.")
