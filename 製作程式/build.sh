set -e; export FONTCONFIG_FILE=$PWD/fc.conf; true
for i in 1 2 3; do python3 body.py
soffice --headless --convert-to 'pdf:writer_pdf_Export:{"ExportBookmarksToPDFDestination":{"type":"boolean","value":"true"},"ExportBookmarks":{"type":"boolean","value":"true"},"UseTaggedPDF":{"type":"boolean","value":"true"}}' out.docx >/dev/null 2>&1
python3 - <<'P'
import pymupdf,json
D=pymupdf.open("out.pdf");n=D.resolve_names();b=json.load(open("bms.json"))
m={x:n[x]["page"]+1 for x in b if x in n};print(len(D),len(b),len(m),[x for x in b if x not in n][:5])
import os
o=json.load(open("pages.json")) if os.path.exists("pages.json") else {}
print("changed",sum(o.get(k)!=v for k,v in m.items()));json.dump(m,open("pages.json","w"))
P
done
