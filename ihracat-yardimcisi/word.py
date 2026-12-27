"""Kullanim: word.py cikti.docx mesajlar.md [...]  -- ek kutuphanesiz sade Word. Var olan dosyayi ezmez."""
import os,re,sys,zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
if len(sys.argv)<3: sys.exit(__doc__)
if os.path.exists(sys.argv[1]): sys.exit(sys.argv[1]+' zaten var; ustune yazilmadi.')
B=[]
def para(t,size=22,bold=False,italic=False,brk=False):
    ar=bool(re.search('[\u0600-\u06ff]',t))
    rp=('<w:b/>' if bold else '')+('<w:i/>' if italic else '')+f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'+('<w:rtl/>' if ar else '')
    pp=('<w:pageBreakBefore/>' if brk else '')+('<w:bidi/>' if ar else '')+'<w:spacing w:after="120"/>'
    B.append(f'<w:p><w:pPr>{pp}</w:pPr><w:r><w:rPr>{rp}</w:rPr><w:t xml:space="preserve">{escape(t)}</w:t></w:r></w:p>')
for n,path in enumerate(sys.argv[2:]):
    brk=n>0
    for s in open(path,encoding='utf-8-sig').read().split('\n'):
        s=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',s).rstrip()
        if not s or s=='---' or s.startswith('```'): continue
        m=re.match(r'(#+) (.*)',s)
        if m: para(m[2],{1:32,2:28}.get(len(m[1]),24),bold=True,brk=brk)
        else:
            q=s.startswith('>'); t=s.lstrip('> ').replace('**','')
            if not t: continue
            para('• '+t[2:] if t.startswith('- ') else t,italic=q,brk=brk)
        brk=False
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
doc=f'<?xml version="1.0" encoding="UTF-8"?><w:document xmlns:w="{W}"><w:body>{"".join(B)}</w:body></w:document>'
ET.fromstring(doc.encode())
H='<?xml version="1.0" encoding="UTF-8"?>'
with zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml',H+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
    z.writestr('_rels/.rels',H+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
    z.writestr('word/document.xml',doc)
print(len(B),'paragraf yazildi')
