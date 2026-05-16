"""
Kaabe v4 — Academic AI Platform (كعبه)
Fast · Bilingual EN/AR · Real Word/PPTX output
Zero external packages — streamlit + requests only
"""
import streamlit as st
import requests, json, re, base64, io, zipfile, random

st.set_page_config(page_title="Kaabe — Academic AI", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500;600&family=Amiri:wght@400;700&display=swap');
*{box-sizing:border-box;}
html,body,[class*=css]{font-family:'DM Sans',sans-serif;background:#07090f!important;color:#dde3ee!important;}
.stApp{background:#07090f!important;}
section[data-testid=stSidebar]{background:#04060c!important;border-right:1px solid #141c2e;}
section[data-testid=stSidebar] *{color:#7a8daa!important;}
#MainMenu,footer,header{visibility:hidden;}
.hero{background:linear-gradient(135deg,#0c1524,#0f1e3a,#0c1524);border:1px solid #1c304e;border-radius:16px;padding:1.6rem 2.2rem;margin-bottom:1.2rem;display:flex;align-items:center;gap:1.4rem;}
.hero-ico{width:54px;height:54px;border-radius:12px;background:linear-gradient(135deg,#1e5fa8,#2d7dd2);display:flex;align-items:center;justify-content:center;font-size:1.7rem;flex-shrink:0;box-shadow:0 4px 14px rgba(45,125,210,.35);}
.hero h1{font-family:'Syne',sans-serif;font-size:1.75rem;font-weight:800;color:#fff;margin:0 0 2px;}
.hero .ar{font-family:'Amiri',serif;font-size:1rem;color:#4a9ede;margin:0 0 .25rem;direction:rtl;}
.hero p{font-size:.8rem;color:#5a7099;margin:0;}
.hero-right{margin-left:auto;display:flex;flex-direction:column;gap:4px;align-items:flex-end;}
.pill{display:inline-flex;align-items:center;gap:4px;background:#0d1628;border:1px solid #1a2a45;border-radius:20px;padding:3px 10px;font-size:.73rem;color:#8899bb;}
.pill b{color:#fff;}
.card{background:#0c1422;border:1px solid #141c2e;border-radius:11px;padding:1.1rem 1.3rem;margin-bottom:.8rem;}
.ctitle{font-family:'Syne',sans-serif;font-size:.92rem;font-weight:700;color:#fff;margin-bottom:.6rem;}
.mcq-wrap{background:#090e1a;border:1px solid #141c2e;border-radius:9px;padding:1rem 1.1rem;margin-bottom:.7rem;}
.mcq-q{font-weight:600;font-size:.9rem;color:#e0e8f8;margin-bottom:.5rem;}
.mcq-ar{font-family:'Amiri',serif;font-size:.92rem;color:#7ab3d4;direction:rtl;text-align:right;margin-bottom:.4rem;}
.mcq-opt{display:flex;align-items:flex-start;gap:8px;padding:.28rem .4rem;border-radius:5px;font-size:.83rem;color:#8899bb;margin-bottom:2px;border:1px solid transparent;}
.mcq-opt.ok{background:#071a0e;border-color:#14532d;color:#4ade80;}
.mcq-ltr{font-family:'Syne',sans-serif;font-weight:700;color:#2563eb;min-width:17px;}
.mcq-exp{background:#0c1e33;border-left:3px solid #2563eb;border-radius:0 5px 5px 0;padding:.4rem .7rem;font-size:.77rem;color:#7ab3d4;margin-top:.4rem;}
.fc{background:linear-gradient(135deg,#0b1730,#0f1e38);border:1px solid #1e3a6a;border-radius:13px;padding:1.8rem;text-align:center;min-height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center;margin-bottom:.9rem;cursor:pointer;transition:all .2s;}
.fc:hover{border-color:#2563eb;transform:translateY(-2px);}
.fc-lbl{font-size:.64rem;color:#2563eb;text-transform:uppercase;letter-spacing:.12em;margin-bottom:.6rem;}
.fc-txt{font-size:1rem;font-weight:600;color:#e0e8f8;}
.fc-ar{font-family:'Amiri',serif;font-size:.97rem;color:#7ab3d4;direction:rtl;margin-top:.5rem;}
.sum-s{background:#090e1a;border:1px solid #141c2e;border-radius:9px;padding:1rem 1.1rem;margin-bottom:.65rem;}
.sum-h{font-family:'Syne',sans-serif;font-size:.88rem;font-weight:700;color:#2563eb;margin-bottom:.35rem;}
.sum-ar{font-family:'Amiri',serif;font-size:.9rem;color:#4a9ede;direction:rtl;text-align:right;margin-bottom:.3rem;}
.sum-txt{font-size:.83rem;color:#8899bb;line-height:1.7;}
.kterm{display:inline-block;background:#0c1e33;border:1px solid #1e3a6a;border-radius:5px;padding:2px 8px;font-size:.75rem;color:#60a5fa;margin:2px;}
.exam-sec{background:#0d1628;border:1px solid #1e3a6a;border-radius:7px;padding:.5rem .9rem;font-family:'Syne',sans-serif;font-size:.85rem;font-weight:700;color:#93c5fd;margin:.7rem 0 .4rem;}
.exam-q{padding:.4rem 0;border-bottom:1px solid #111826;font-size:.86rem;color:#ccd6f6;}
.exam-qn{color:#2563eb;font-weight:700;margin-right:5px;}
.mktag{float:right;background:#0c1628;border:1px solid #1e3a6a;border-radius:20px;padding:1px 7px;font-size:.69rem;color:#7ab3d4;}
.ans-ln{border-bottom:1px dashed #1e2a40;height:22px;margin:.25rem 0;}
.qmsg{padding:.7rem .9rem;border-radius:9px;margin-bottom:.5rem;font-size:.86rem;line-height:1.6;}
.quser{background:#0c1e33;border:1px solid #1e3a6a;color:#c0d4f5;text-align:right;}
.qai{background:#090e1a;border:1px solid #141c2e;color:#8ab4d4;}
.qlbl{font-size:.63rem;font-weight:700;text-transform:uppercase;letter-spacing:.1em;color:#2563eb;margin-bottom:.22rem;}
.pb{background:#0d1628;border-radius:6px;height:4px;overflow:hidden;margin:.35rem 0;}
.pf{height:100%;border-radius:6px;background:linear-gradient(90deg,#2563eb,#10b981);transition:width .3s ease;}
.sbox{background:#090e1a;border:1px solid #141c2e;border-radius:9px;padding:.85rem 1rem;font-size:.78rem;color:#5a7099;line-height:1.65;}
.sbox b{color:#dde3ee;}
div[data-testid="stExpander"]{background:#090e1a;border:1px solid #141c2e;border-radius:8px;}
.stButton>button{font-family:'DM Sans',sans-serif!important;}
.stTextInput>div>div,.stTextArea textarea,.stSelectbox>div>div,.stNumberInput>div>div>input{background:#0d1628!important;border-color:#1a2a45!important;color:#dde3ee!important;}
.stTabs [data-baseweb=tab-list]{background:#0d1628;border-radius:7px;padding:3px;gap:3px;}
.stTabs [data-baseweb=tab]{color:#5a7099!important;font-family:'DM Sans',sans-serif!important;font-size:12px!important;}
.stTabs [aria-selected=true]{background:#1a2a45!important;color:#fff!important;border-radius:5px!important;}
</style>
""", unsafe_allow_html=True)

# ── THEMES ────────────────────────────────────────────────────
THEMES = {
    "Academic Dark":   {"bg":"0F1729","tb":"1E293B","ac":"60A5FA","tx":"F8FAFC","su":"94A3B8","bx":"182538","mn":"93C5FD"},
    "Royal Blue":      {"bg":"0A1940","tb":"0F2850","ac":"3B82F6","tx":"FFFFFF","su":"93C5FD","bx":"143264","mn":"BAE6FD"},
    "Forest Scholar":  {"bg":"0A1A0A","tb":"142E14","ac":"4ADE80","tx":"F0FDF4","su":"86EFAC","bx":"143214","mn":"BBF7D0"},
    "Executive White": {"bg":"FFFFFF","tb":"EFF6FF","ac":"1D4ED8","tx":"0F172A","su":"475569","bx":"F1F5F9","mn":"1E40AF"},
    "Crimson Power":   {"bg":"140505","tb":"280A0A","ac":"EF4444","tx":"FEF2F2","su":"FCA5A5","bx":"280A0A","mn":"FECACA"},
    "Purple Scholar":  {"bg":"0F0A1A","tb":"1E1040","ac":"A855F7","tx":"FAF5FF","su":"D8B4FE","bx":"1A1035","mn":"E9D5FF"},
    "Teal Modern":     {"bg":"021B1F","tb":"083344","ac":"06B6D4","tx":"ECFEFF","su":"67E8F9","bx":"0E3A45","mn":"A5F3FC"},
    "Gold Prestige":   {"bg":"1A1400","tb":"2D2200","ac":"F59E0B","tx":"FFFBEB","su":"FCD34D","bx":"2A1F00","mn":"FDE68A"},
}

# Two static dicts — picked at runtime based on ar_only
SECTION_TYPES_EN = {
    "mcq":          "MCQ (Multiple Choice)",
    "true_false":   "True / False",
    "short_answer": "Short Answer",
    "long_answer":  "Long Answer / Essay",
    "calculation":  "Calculation",
    "fill_blank":   "Fill in the Blank",
    "matching":     "Matching",
    "case_study":   "Case Study",
}
SECTION_TYPES_AR = {
    "mcq":          "اختيار من متعدد",
    "true_false":   "صح أو خطأ",
    "short_answer": "إجابة قصيرة",
    "long_answer":  "إجابة مطولة",
    "calculation":  "حساب ومسائل",
    "fill_blank":   "أكمل الفراغ",
    "matching":     "مطابقة",
    "case_study":   "دراسة حالة",
}

# ── GEMINI — fast, single best model first ────────────────────
def call_gemini(api_key, prompt, pdf_b64=None, tokens=3500, json_mode=True):
    """Tries 5 models in order. Auto-retries on 404 and 429 rate limits."""
    MODELS = [
        "gemini-2.5-flash",
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
        "gemini-2.5-flash-lite",
    ]
    parts = []
    if pdf_b64:
        parts.append({"inline_data": {"mime_type": "application/pdf", "data": pdf_b64}})
    parts.append({"text": prompt})
    cfg = {"temperature": 0.1, "maxOutputTokens": tokens}
    if json_mode:
        cfg["responseMimeType"] = "application/json"
    last_err = ""
    for model in MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        try:
            r = requests.post(
                url,
                json={"contents": [{"parts": parts}], "generationConfig": cfg},
                timeout=60
            )
        except requests.exceptions.Timeout:
            raise ValueError("⏱️ Request timed out. Try a shorter PDF or fewer questions.")
        except requests.exceptions.ConnectionError:
            raise ValueError("🌐 No internet connection.")
        if r.status_code == 200:
            try:
                return r.json()["candidates"][0]["content"]["parts"][0]["text"]
            except (KeyError, IndexError):
                raise ValueError("Unexpected API response format.")
        elif r.status_code == 404:
            last_err = f"Model {model} not found"
            continue
        elif r.status_code == 429:
            # Auto-retry on next model instead of crashing
            last_err = f"Rate limit on {model}"
            continue
        elif r.status_code == 403:
            raise ValueError("🔑 Invalid API key. Get your free key at aistudio.google.com/app/apikey")
        elif r.status_code == 400:
            raise ValueError("📄 PDF may be too large. Try a document under 5MB.")
        else:
            last_err = f"Error {r.status_code}"
            continue
    raise ValueError(
        f"All Gemini models are busy or unavailable. Last: {last_err}\n\n"
        f"✅ Try this:\n"
        f"• Wait 60 seconds and click Generate again\n"
        f"• Reduce number of slides/questions in sidebar\n"
        f"• The free tier allows 15 requests per minute"
    )

# ── JSON REPAIR ────────────────────────────────────────────────
def safe_parse(raw: str) -> dict:
    t = raw.strip()
    t = re.sub(r"^```(?:json)?", "", t).strip()
    t = re.sub(r"```$", "", t).strip()
    s = t.find("{"); e = t.rfind("}") + 1
    if s == -1: raise ValueError("No JSON found in AI response. Click Generate again.")
    c = t[s:e]
    # fix literal newlines in strings
    r2 = []; in_s = False; esc = False
    for ch in c:
        if esc: r2.append(ch); esc = False; continue
        if ch == "\\" and in_s: esc = True; r2.append(ch); continue
        if ch == '"': in_s = not in_s; r2.append(ch); continue
        if in_s and ch in "\n\r": r2.append(" "); continue
        r2.append(ch)
    c = "".join(r2)
    c = re.sub(r",\s*([\}\]])", r"\1", c)
    c = re.sub(r'(?<!\\)\\([^"\\/bfnrtu])', r' ', c)
    try: return json.loads(c)
    except:
        # close unclosed structures
        stk = []; in_s = False; esc = False
        for ch in c:
            if esc: esc = False; continue
            if ch == "\\" and in_s: esc = True; continue
            if ch == '"': in_s = not in_s; continue
            if not in_s:
                if ch in "{[": stk.append("}" if ch == "{" else "]")
                elif ch in "}]" and stk and stk[-1] == ch: stk.pop()
        c = c + "".join(reversed(stk))
        c = re.sub(r",\s*([\}\]])", r"\1", c)
        try: return json.loads(c)
        except: raise ValueError("Could not parse AI response. Click Generate again.")

# ══════════════════════════════════════════════════════════════
# WORD DOCX BUILDER — zero external packages
# ══════════════════════════════════════════════════════════════
def we(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;")

def build_docx(body_xml: str) -> bytes:
    CT = "application/vnd.openxmlformats-officedocument"
    content_types = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml"  ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="{CT}.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml"   ContentType="{CT}.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml" ContentType="{CT}.wordprocessingml.settings+xml"/>
</Types>"""
    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""
    doc_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles"   Target="styles.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
</Relationships>"""
    styles = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults><w:rPrDefault><w:rPr>
    <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Amiri"/>
    <w:sz w:val="24"/><w:szCs w:val="24"/>
  </w:rPr></w:rPrDefault></w:docDefaults>
  <w:style w:type="paragraph" w:styleId="Normal">
    <w:name w:val="Normal"/>
    <w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="H1">
    <w:name w:val="heading 1"/>
    <w:pPr><w:spacing w:before="240" w:after="120"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="36"/><w:color w:val="1D3461"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="H2">
    <w:name w:val="heading 2"/>
    <w:pPr><w:spacing w:before="200" w:after="80"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="28"/><w:color w:val="1E4D8C"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="AR">
    <w:name w:val="Arabic"/>
    <w:pPr><w:bidi/><w:jc w:val="right"/><w:spacing w:after="80"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Amiri" w:hAnsi="Amiri" w:cs="Amiri"/>
    <w:sz w:val="24"/><w:szCs w:val="24"/><w:color w:val="1E3A5F"/></w:rPr>
  </w:style>
</w:styles>"""
    settings = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:defaultTabStop w:val="720"/>
</w:settings>"""
    document = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>{body_xml}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080"/>
    </w:sectPr>
  </w:body>
</w:document>"""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", document)
        z.writestr("word/_rels/document.xml.rels", doc_rels)
        z.writestr("word/styles.xml", styles)
        z.writestr("word/settings.xml", settings)
    buf.seek(0)
    return buf.read()

def wp(text, bold=False, italic=False, sz=24, color=None, align="left", after=120, indent=0, rtl=False, font=None):
    b = "<w:b/>" if bold else ""
    i = "<w:i/>" if italic else ""
    co = f'<w:color w:val="{color}"/>' if color else ""
    fn_tag = f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>' if font else ""
    rt = "<w:rtl/>" if rtl else ""
    bidi = "<w:bidi/>" if rtl else ""
    alg = {"left":"left","center":"center","right":"right","justify":"both"}.get(align,"left")
    ind_tag = f'<w:ind w:left="{indent}"/>' if indent else ""
    return (f'<w:p><w:pPr><w:jc w:val="{alg}"/><w:spacing w:after="{after}"/>{ind_tag}{bidi}</w:pPr>'
            f'<w:r><w:rPr>{b}{i}{co}{fn_tag}{rt}<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>'
            f'<w:t xml:space="preserve">{we(text)}</w:t></w:r></w:p>')

def wp_ar(text, sz=24, color="1E3A5F", after=100):
    return (f'<w:p><w:pPr><w:bidi/><w:jc w:val="right"/><w:spacing w:after="{after}"/></w:pPr>'
            f'<w:r><w:rPr><w:rFonts w:ascii="Amiri" w:hAnsi="Amiri" w:cs="Amiri"/>'
            f'<w:rtl/><w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/><w:color w:val="{color}"/></w:rPr>'
            f'<w:t xml:space="preserve">{we(text)}</w:t></w:r></w:p>')

def wp_runs(runs, align="left", after=120, indent=0):
    alg = {"left":"left","center":"center","right":"right"}.get(align,"left")
    ind_tag = f'<w:ind w:left="{indent}"/>' if indent else ""
    xml = ""
    for r in runs:
        b = "<w:b/>" if r.get("b") else ""
        i = "<w:i/>" if r.get("i") else ""
        sz = r.get("sz", 22)
        rc2 = r.get("co","")
        co = f'<w:color w:val="{rc2}"/>' if rc2 else ""
        fn = r.get("fn","")
        fn_tag = f'<w:rFonts w:ascii="{fn}" w:hAnsi="{fn}" w:cs="{fn}"/>' if fn else ""
        rt = "<w:rtl/>" if r.get("rtl") else ""
        xml += (f'<w:r><w:rPr>{b}{i}{co}{fn_tag}{rt}'
                f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>'
                f'<w:t xml:space="preserve">{we(r.get("t",""))}</w:t></w:r>')
    return f'<w:p><w:pPr><w:jc w:val="{alg}"/><w:spacing w:after="{after}"/>{ind_tag}</w:pPr>{xml}</w:p>'

def wempty(n=1):
    return '<w:p><w:pPr><w:spacing w:after="0"/></w:pPr></w:p>' * n

def whr(col="2563EB"):
    return (f'<w:p><w:pPr><w:pBdr>'
            f'<w:bottom w:val="single" w:sz="6" w:space="1" w:color="{col}"/>'
            f'</w:pBdr><w:spacing w:after="80"/></w:pPr></w:p>')

def wans(n=4):
    lines = ""
    for _ in range(n):
        lines += ('<w:p><w:pPr><w:spacing w:after="0"/>'
                  '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="BBBBBB"/></w:pBdr>'
                  '</w:pPr></w:p>')
    return lines + wempty()

def wtable(h_en, h_ar, rows, cws=None):
    """Real Word table with blue header, alternating rows."""
    n = len(h_en)
    tw = 9360
    if not cws:
        cws = [tw // n] * n

    def cell_hdr(en, ar, cw):
        return (f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="1D3461"/></w:tcPr>'
                f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="60"/></w:pPr>'
                f'<w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>'
                f'<w:t>{we(en)}</w:t></w:r>'
                f'{"<w:r><w:rPr><w:rFonts w:ascii=\"Amiri\" w:hAnsi=\"Amiri\" w:cs=\"Amiri\"/><w:rtl/><w:color w:val=\"BAD0FF\"/><w:sz w:val=\"18\"/><w:szCs w:val=\"18\"/></w:rPr><w:t> | "+we(ar)+"</w:t></w:r>" if ar else ""}'
                f'</w:p></w:tc>')

    def cell_data(val, cw, fill):
        return (f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>'
                f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="60"/></w:pPr>'
                f'<w:r><w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/><w:color w:val="1E293B"/></w:rPr>'
                f'<w:t xml:space="preserve">{we(str(val))}</w:t></w:r></w:p></w:tc>')

    hdr_cells = "".join(cell_hdr(h_en[i], h_ar[i] if i < len(h_ar) else "", cws[i] if i < len(cws) else cws[-1]) for i in range(n))
    body = ""
    for ri, row in enumerate(rows):
        fill = "EEF3FB" if ri % 2 == 0 else "F8FAFF"
        cells = "".join(cell_data(row[ci] if ci < len(row) else "", cws[ci] if ci < len(cws) else cws[-1], fill) for ci in range(n))
        body += f"<w:tr>{cells}</w:tr>"

    return (f'<w:tbl><w:tblPr>'
            f'<w:tblW w:w="{tw}" w:type="dxa"/>'
            f'<w:tblBorders>'
            f'<w:top    w:val="single" w:sz="6" w:color="2563EB"/>'
            f'<w:left   w:val="single" w:sz="6" w:color="2563EB"/>'
            f'<w:bottom w:val="single" w:sz="6" w:color="2563EB"/>'
            f'<w:right  w:val="single" w:sz="6" w:color="2563EB"/>'
            f'<w:insideH w:val="single" w:sz="4" w:color="BFDBFE"/>'
            f'<w:insideV w:val="single" w:sz="4" w:color="BFDBFE"/>'
            f'</w:tblBorders>'
            f'<w:tblCellMar><w:top w:w="80" w:type="dxa"/><w:left w:w="120" w:type="dxa"/>'
            f'<w:bottom w:w="80" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tblCellMar>'
            f'</w:tblPr>'
            f'<w:tr>{hdr_cells}</w:tr>{body}</w:tbl>{wempty()}')

def wcover(title_en, title_ar, meta):
    p = []
    p.append(f'<w:p><w:pPr><w:pBdr><w:top w:val="single" w:sz="12" w:space="1" w:color="1D3461"/></w:pBdr><w:spacing w:after="80"/></w:pPr></w:p>')
    p.append(wp(title_en, bold=True, sz=36, color="1D3461", align="center", after=60))
    if title_ar:
        p.append(wp_ar(title_ar, sz=30, color="1E4D8C", after=80))
    for en, ar in meta:
        p.append(wp_runs([{"t": en, "sz": 20, "b": True, "co": "1D3461"},
                          {"t": "  |  " + ar if ar else "", "sz": 20, "co": "374151", "fn": "Amiri", "rtl": bool(ar)}],
                         after=60))
    p.append(f'<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="12" w:space="1" w:color="1D3461"/></w:pBdr><w:spacing w:after="160"/></w:pPr></w:p>')
    return "".join(p)

# ── MCQ DOCX ──────────────────────────────────────────────────
def make_mcq_docx(data, show_ans, show_ar):
    p = []
    p.append(wcover("MCQ — " + data.get("subject",""), "أسئلة متعددة — " + data.get("subject_ar",""), []))
    for q in data.get("questions", []):
        p.append(wp_runs([
            {"t": f"Q{q.get('num','')}. ", "b": True, "sz": 24, "co": "1D3461"},
            {"t": q.get("question",""), "sz": 22},
            {"t": f"  [{q.get('difficulty','')}]", "sz": 18, "co": "888888", "i": True},
        ], after=60))
        if show_ar and q.get("question_ar"):
            p.append(wp_ar(q["question_ar"], sz=22, after=60))
        opts = q.get("options", {})
        if opts:
            rows = [[k, opts[k]] for k in sorted(opts.keys())]
            p.append(wtable(["Option", "Text"], ["الخيار", "النص"], rows, cws=[900, 8460]))
        if show_ans:
            corr = q.get("correct","")
            if corr:
                p.append(wp_runs([{"t":"✓ Answer: ","b":True,"sz":20,"co":"16A34A"},
                                   {"t":f"{corr} — {opts.get(corr,'')}","sz":20,"co":"16A34A"}], indent=360, after=40))
            if q.get("explanation"):
                p.append(wp(q["explanation"], italic=True, sz=20, color="374151", indent=360, after=60))
                if show_ar and q.get("explanation_ar"):
                    p.append(wp_ar(q["explanation_ar"], sz=20, after=60))
        p.append(wempty())
    return build_docx("".join(p))

# ── EXAM DOCX ─────────────────────────────────────────────────
def make_exam_docx(data, incl_ms, show_ar):
    p = []
    p.append(wcover(
        data.get("title","EXAMINATION"),
        data.get("title_ar","اختبار"),
        [
            (f"Institution: {data.get('institution','')}", data.get("institution_ar","")),
            (f"Course: {data.get('course','')}  |  Duration: {data.get('duration','')}  |  Total: {data.get('total_marks','')} marks",
             f"المادة: {data.get('course_ar','')}  |  المدة: {data.get('duration','')}  |  المجموع: {data.get('total_marks','')}"),
            (f"Lecturer: {data.get('lecturer','')}", data.get("lecturer_ar","")),
            (f"Date: {data.get('date','_______________')}", f"التاريخ: {data.get('date','_______________')}"),
            ("Student Name: ___________________________", "اسم الطالب: ___________________________"),
        ]
    ))
    p.append(wp("Instructions | التعليمات", bold=True, sz=26, color="1D3461", after=80))
    for inst in data.get("instructions", []):
        en = inst.get("en","") if isinstance(inst,dict) else str(inst)
        ar = inst.get("ar","") if isinstance(inst,dict) else ""
        p.append(wp_runs([{"t":"• ","b":True,"co":"2563EB","sz":22},
                           {"t":en,"sz":22},
                           {"t":"  |  "+ar if ar and show_ar else "","sz":20,"co":"374151","fn":"Amiri","rtl":bool(ar)}], after=50))
    p.append(wempty())

    for sec in data.get("sections", []):
        p.append(whr())
        name = sec.get("name",""); name_ar = sec.get("name_ar","")
        desc = sec.get("description",""); mks = sec.get("marks","")
        p.append(wp_runs([
            {"t": f"{name}  —  {desc}  ({mks} marks)", "b": True, "sz": 26, "co": "1D3461"},
        ], after=60))
        if show_ar and name_ar:
            p.append(wp_ar(f"{name_ar}  —  {sec.get('description_ar','')}  ({mks} درجة)", sz=22, after=80))
        ins = sec.get("instructions",""); ins_ar = sec.get("instructions_ar","")
        if ins:
            p.append(wp(ins + ("  |  " + ins_ar if ins_ar and show_ar else ""), italic=True, sz=20, color="555555", after=100))

        stype = sec.get("type","short_answer")

        # Matching — render as real table
        if stype == "matching" and sec.get("col_a") and sec.get("col_b"):
            rows = list(zip(
                [f"{i+1}. {v}" for i,v in enumerate(sec["col_a"])],
                [f"{chr(65+i)}. {v}" for i,v in enumerate(sec["col_b"])]
            ))
            p.append(wtable(["Column A | العمود أ","Column B | العمود ب"],["",""],rows,cws=[4680,4680]))

        for q in sec.get("questions", []):
            qn = q.get("num",""); qt = q.get("text",""); qar = q.get("text_ar",""); qmk = q.get("marks","")
            p.append(wp_runs([
                {"t": f"Q{qn}.  ", "b": True, "sz": 24, "co": "1D3461"},
                {"t": qt, "sz": 22},
                {"t": f"  [{qmk} marks]", "b": True, "sz": 20, "co": "2563EB", "i": True},
            ], after=60))
            if show_ar and qar:
                p.append(wp_ar(qar, sz=20, after=60))

            if stype == "mcq" and q.get("options"):
                rows = [[k, q["options"][k]] for k in sorted(q["options"].keys())]
                p.append(wtable(["","Option | الخيار"],["",""],rows,cws=[720,8640]))
            elif q.get("parts"):
                for pt in q["parts"]:
                    p.append(wp_runs([
                        {"t": f"  ({pt.get('part','')})  ", "b": True, "sz": 22, "co": "2563EB"},
                        {"t": pt.get("text",""), "sz": 22},
                        {"t": f"  [{pt.get('marks','')} marks]", "sz": 18, "co": "888888", "i": True},
                    ], indent=360, after=50))
                    if show_ar and pt.get("text_ar"):
                        p.append(wp_ar(pt["text_ar"], sz=20, after=50))
                    p.append(wans(pt.get("answer_lines", 3)))
            elif stype not in ("mcq", "matching"):
                p.append(wans(q.get("answer_lines", 4)))

        p.append(wempty())

    if incl_ms:
        p.append(wp("─"*80, sz=8, color="CCCCCC"))
        p.append(wempty())
        p.append(wcover("MARK SCHEME", "مخطط التصحيح", [(data.get("title",""),"")]))
        for sec in data.get("sections",[]):
            p.append(wp(sec.get("name",""), bold=True, sz=24, color="1D3461", after=80))
            for q in sec.get("questions",[]):
                p.append(wp_runs([
                    {"t":f"Q{q.get('num','')}  [{q.get('marks','')} marks]:  ","b":True,"sz":22,"co":"1D3461"},
                    {"t":q.get("model_answer",""),"sz":22},
                ], after=60))
                if show_ar and q.get("model_answer_ar"):
                    p.append(wp_ar(q["model_answer_ar"], sz=20, after=60))
                if q.get("correct"):
                    corr = q["correct"]; opts = q.get("options",{})
                    p.append(wp_runs([{"t":f"   ✓ {corr}: {opts.get(corr,'')}","b":True,"sz":20,"co":"16A34A"}], indent=360, after=40))
                if q.get("parts"):
                    for pt in q["parts"]:
                        p.append(wp_runs([
                            {"t":f"   ({pt.get('part','')}) ","b":True,"sz":20,"co":"2563EB"},
                            {"t":pt.get("model_answer",""),"sz":20},
                        ], indent=360, after=40))
                p.append(wempty())
    return build_docx("".join(p))

# ── SUMMARY DOCX ──────────────────────────────────────────────
def make_summary_docx(data, show_ar):
    p = []
    p.append(wcover(data.get("title","Summary"), data.get("title_ar","ملخص"),
                    [(data.get("subject",""), data.get("subject_ar",""))]))
    p.append(wp("Overview | نظرة عامة", bold=True, sz=26, color="1D3461", after=80))
    p.append(wp(data.get("overview",""), sz=22, after=80))
    if show_ar and data.get("overview_ar"):
        p.append(wp_ar(data["overview_ar"], sz=22, after=120))

    for sec in data.get("sections",[]):
        p.append(wp(sec.get("heading",""), bold=True, sz=26, color="1E4D8C", after=70))
        if show_ar and sec.get("heading_ar"):
            p.append(wp_ar(sec["heading_ar"], sz=24, color="2563EB", after=60))
        p.append(wp(sec.get("summary",""), sz=22, after=70))
        if show_ar and sec.get("summary_ar"):
            p.append(wp_ar(sec["summary_ar"], sz=20, after=80))
        kps = sec.get("key_points",[]); kps_ar = (sec.get("key_points_ar",[]) or []) + [""]*20
        for kp, kp_ar in zip(kps, kps_ar):
            line = f"▸  {kp}" + (f"  |  {kp_ar}" if kp_ar and show_ar else "")
            p.append(wp(line, sz=22, color="2563EB", after=40))
        p.append(wempty())

    if data.get("key_terms"):
        p.append(wp("Key Terms & Definitions | المصطلحات والتعريفات", bold=True, sz=26, color="1D3461", after=80))
        rows = [[kt.get("term",""), kt.get("term_ar",""), kt.get("definition",""), kt.get("definition_ar","")] for kt in data["key_terms"]]
        p.append(wtable(["Term","المصطلح","Definition","التعريف"],["","","",""],rows,cws=[1560,1560,3120,3120]))

    if data.get("formulas"):
        p.append(wempty())
        p.append(wp("Key Formulas | الصيغ الأساسية", bold=True, sz=26, color="1D3461", after=80))
        rows = [[f.get("name",""), f.get("name_ar",""), f.get("formula",""), f.get("meaning",""), f.get("meaning_ar","")] for f in data["formulas"]]
        p.append(wtable(["Name","الاسم","Formula / الصيغة","Meaning","المعنى"],["","","","",""],rows,cws=[1560,1560,2200,2200,1840]))

    if data.get("key_conclusions"):
        p.append(wempty())
        p.append(wp("Key Conclusions | الاستنتاجات", bold=True, sz=26, color="1D3461", after=80))
        concs_ar = (data.get("key_conclusions_ar",[]) or []) + [""]*20
        for c, c_ar in zip(data["key_conclusions"], concs_ar):
            line = f"✓  {c}" + (f"  |  {c_ar}" if c_ar and show_ar else "")
            p.append(wp(line, bold=True, sz=22, color="16A34A", after=50))
    return build_docx("".join(p))

# ══════════════════════════════════════════════════════════════
# PPTX BUILDER — advanced professional design
# ══════════════════════════════════════════════════════════════

# ══════════════════════════════════════════════════════════════
# PPTX BUILDER — Premium design matching reference slides
# ══════════════════════════════════════════════════════════════
def emu(i): return int(i * 914400)
def pt_(p): return int(p * 12700)
SW = emu(13.33); SH = emu(7.5)

def xe(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;").replace("'","&apos;")

def is_ar(text):
    return any('\u0600' <= c <= '\u06FF' for c in str(text))

def smart_font(text, default="Calibri"):
    return "Amiri" if is_ar(text) else default

def smart_align(text, default="l"):
    return "r" if is_ar(text) else default

# ── Low-level XML primitives ──────────────────────────────────
def rect(n, x, y, w, h, fill, ln=None, lw=0):
    line = (f'<a:ln w="{pt_(lw)}"><a:solidFill><a:srgbClr val="{ln}"/></a:solidFill></a:ln>'
            if ln and lw > 0 else '<a:ln><a:noFill/></a:ln>')
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="1" name="{n}"/>'
            f'<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
            f'<a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>{line}</p:spPr></p:sp>')

def para(text, sz, bold=False, italic=False, col="FFFFFF",
         alg=None, font=None, bul="", spc=0, rtl=None):
    text = str(text)
    a   = alg  if alg  is not None else smart_align(text)
    fn  = font if font is not None else smart_font(text)
    rt  = rtl  if rtl  is not None else is_ar(text)
    a2  = {"l":"l","c":"ctr","r":"r"}.get(a,"l")
    b   = ' b="1"' if bold   else ""
    i   = ' i="1"' if italic else ""
    bx  = f'<a:buChar char="{xe(bul)}"/>' if bul else "<a:buNone/>"
    sa  = f'<a:spcAft><a:spcPts val="{spc*100}"/></a:spcAft>' if spc else ""
    ra  = ' rtl="1"' if rt else ""
    lng = "ar-SA" if rt else "en-US"
    return (f'<a:p><a:pPr algn="{a2}" indent="0" marL="114300"{ra}>{bx}{sa}</a:pPr>'
            f'<a:r><a:rPr lang="{lng}" sz="{int(sz*100)}" dirty="0"{b}{i}>'
            f'<a:solidFill><a:srgbClr val="{col}"/></a:solidFill>'
            f'<a:latin typeface="{fn}"/></a:rPr>'
            f'<a:t>{xe(text)}</a:t></a:r></a:p>')

def txbox(n, x, y, w, h, paras, wrap="square"):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="2" name="{n}"/>'
            f'<p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
            f'<a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="{wrap}" lIns="45720" rIns="45720" tIns="45720" bIns="45720"/>'
            f'<a:lstStyle/>{"".join(paras)}</p:txBody></p:sp>')

def slide_xml(shapes, bg="1A2744"):
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            f' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            f' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            f'<p:cSld><p:bg><p:bgPr>'
            f'<a:solidFill><a:srgbClr val="{bg}"/></a:solidFill>'
            f'<a:effectLst/></p:bgPr></p:bg><p:spTree>'
            f'<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            f'<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{SW}" cy="{SH}"/>'
            f'<a:chOff x="0" y="0"/><a:chExt cx="{SW}" cy="{SH}"/></a:xfrm></p:grpSpPr>'
            f'{"".join(shapes)}</p:spTree></p:cSld></p:sld>')

def footer_bar(T, slide_title="", lecturer="", institution=""):
    """Bottom footer bar like the reference slides."""
    footer_text = ""
    parts = [p for p in [slide_title, lecturer, institution] if p]
    if parts:
        footer_text = "  |  ".join(parts)
    return [
        rect("ftbg", 0, 7.18, 13.33, 0.32, T["footer_bg"]),
        txbox("ft", 0.3, 7.19, 12.73, 0.3,
              [para(footer_text, 9, col=T["footer_txt"], alg="c", italic=True)])
    ]

def slide_num(n, T):
    return txbox("pg", 12.6, 0.08, 0.55, 0.32,
                 [para(str(n), 11, col=T["gold"], alg="r", bold=True)])

# ── Themes matching the reference style ──────────────────────
THEMES = {
    "Academic Dark": {
        "bg":"1A2744","hdr_bg":"1A2744","hdr_line":"C8960C",
        "card_bg":"FFFFFF","card_border":"E8EDF5","card_left":"1A2744",
        "title_col":"FFFFFF","sub_col":"C8960C","body_col":"2D3748",
        "bullet_col":"1A2744","accent":"C8960C","gold":"C8960C",
        "formula_bg":"1A2744","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"1A2744","stat_lbl":"4A5568",
        "footer_bg":"0F1A2E","footer_txt":"8899BB",
        "tbl_hdr":"1A2744","tbl_even":"EEF2FF","tbl_odd":"F8FAFF",
    },
    "Forest Scholar": {
        "bg":"F5F5F0","hdr_bg":"1B3A2D","hdr_line":"C8960C",
        "card_bg":"FFFFFF","card_border":"D4E6D9","card_left":"1B3A2D",
        "title_col":"FFFFFF","sub_col":"C8960C","body_col":"2D3748",
        "bullet_col":"1B3A2D","accent":"C8960C","gold":"C8960C",
        "formula_bg":"1B3A2D","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"1B3A2D","stat_lbl":"4A5568",
        "footer_bg":"0F2218","footer_txt":"8AA89A",
        "tbl_hdr":"1B3A2D","tbl_even":"EEF5F0","tbl_odd":"F8FBF9",
    },
    "Royal Blue": {
        "bg":"EEF2FF","hdr_bg":"1E3A8A","hdr_line":"F59E0B",
        "card_bg":"FFFFFF","card_border":"BFDBFE","card_left":"1E3A8A",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1E293B",
        "bullet_col":"1E3A8A","accent":"1E3A8A","gold":"F59E0B",
        "formula_bg":"1E3A8A","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"1E3A8A","stat_lbl":"4A5568",
        "footer_bg":"1E3A8A","footer_txt":"BFDBFE",
        "tbl_hdr":"1E3A8A","tbl_even":"EEF2FF","tbl_odd":"F8FAFF",
    },
    "Executive White": {
        "bg":"F7F8FA","hdr_bg":"1F2937","hdr_line":"6366F1",
        "card_bg":"FFFFFF","card_border":"E5E7EB","card_left":"1F2937",
        "title_col":"FFFFFF","sub_col":"A5B4FC","body_col":"1F2937",
        "bullet_col":"1F2937","accent":"6366F1","gold":"6366F1",
        "formula_bg":"1F2937","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"1F2937","stat_lbl":"6B7280",
        "footer_bg":"1F2937","footer_txt":"9CA3AF",
        "tbl_hdr":"1F2937","tbl_even":"F3F4F6","tbl_odd":"FFFFFF",
    },
    "Crimson Power": {
        "bg":"FFF5F5","hdr_bg":"7F1D1D","hdr_line":"F59E0B",
        "card_bg":"FFFFFF","card_border":"FECACA","card_left":"7F1D1D",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1F2937",
        "bullet_col":"7F1D1D","accent":"7F1D1D","gold":"F59E0B",
        "formula_bg":"7F1D1D","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"7F1D1D","stat_lbl":"4A5568",
        "footer_bg":"7F1D1D","footer_txt":"FECACA",
        "tbl_hdr":"7F1D1D","tbl_even":"FFF5F5","tbl_odd":"FFFFFF",
    },
    "Purple Scholar": {
        "bg":"FAF5FF","hdr_bg":"4C1D95","hdr_line":"F59E0B",
        "card_bg":"FFFFFF","card_border":"E9D5FF","card_left":"4C1D95",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1F2937",
        "bullet_col":"4C1D95","accent":"4C1D95","gold":"F59E0B",
        "formula_bg":"4C1D95","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"4C1D95","stat_lbl":"4A5568",
        "footer_bg":"3B0764","footer_txt":"E9D5FF",
        "tbl_hdr":"4C1D95","tbl_even":"FAF5FF","tbl_odd":"FFFFFF",
    },
    "Teal Modern": {
        "bg":"F0FDFA","hdr_bg":"134E4A","hdr_line":"F59E0B",
        "card_bg":"FFFFFF","card_border":"99F6E4","card_left":"134E4A",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1F2937",
        "bullet_col":"134E4A","accent":"0D9488","gold":"F59E0B",
        "formula_bg":"134E4A","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"134E4A","stat_lbl":"4A5568",
        "footer_bg":"0F3D3A","footer_txt":"99F6E4",
        "tbl_hdr":"134E4A","tbl_even":"F0FDFA","tbl_odd":"FFFFFF",
    },
    "Gold Prestige": {
        "bg":"FFFDF0","hdr_bg":"78350F","hdr_line":"C8960C",
        "card_bg":"FFFFFF","card_border":"FDE68A","card_left":"78350F",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1F2937",
        "bullet_col":"78350F","accent":"92400E","gold":"C8960C",
        "formula_bg":"78350F","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"78350F","stat_lbl":"4A5568",
        "footer_bg":"78350F","footer_txt":"FDE68A",
        "tbl_hdr":"78350F","tbl_even":"FFFDF0","tbl_odd":"FFFFFF",
    },
}

# ── Math cleaner ──────────────────────────────────────────────
def clean_math(text):
    """Convert LaTeX to clean Unicode for PowerPoint."""
    import re as _re
    t = str(text).replace('$','')
    subs = [
        (_re.compile(r'\\bar\{x\}'), 'x̄'), (_re.compile(r'\\bar\{X\}'), 'X̄'),
        (_re.compile(r'\\bar\{([^}]+)\}'), r'\1̄'),
        (_re.compile(r'\\frac\{([^}]+)\}\{([^}]+)\}'), r'(\1)/(\2)'),
        (_re.compile(r'\\sqrt\{([^}]+)\}'), r'√(\1)'),
        (_re.compile(r'\\sum'), 'Σ'), (_re.compile(r'\\Sigma'), 'Σ'),
        (_re.compile(r'\\alpha'), 'α'), (_re.compile(r'\\beta'), 'β'),
        (_re.compile(r'\\gamma'), 'γ'), (_re.compile(r'\\delta'), 'δ'),
        (_re.compile(r'\\mu'), 'μ'), (_re.compile(r'\\sigma'), 'σ'),
        (_re.compile(r'\\pi'), 'π'), (_re.compile(r'\\theta'), 'θ'),
        (_re.compile(r'\\times'), '×'), (_re.compile(r'\\div'), '÷'),
        (_re.compile(r'\\pm'), '±'), (_re.compile(r'\\neq'), '≠'),
        (_re.compile(r'\\leq'), '≤'), (_re.compile(r'\\geq'), '≥'),
        (_re.compile(r'\\approx'), '≈'), (_re.compile(r'\\infty'), '∞'),
        (_re.compile(r'\\cdot'), '·'), (_re.compile(r'\\rightarrow'), '→'),
        (_re.compile(r'\^\{([^}]+)\}'), r'^\1'),
        (_re.compile(r'_\{([^}]+)\}'),  r'_\1'),
        (_re.compile(r'x_i'), 'xᵢ'), (_re.compile(r'f_i'), 'fᵢ'),
        (_re.compile(r'd_i'), 'dᵢ'), (_re.compile(r'm_i'), 'mᵢ'),
        (_re.compile(r'\{([^}]*)\}'), r'\1'),
        (_re.compile(r'\\([a-zA-Z]+)'), r'\1'),
    ]
    for pat, rep in subs:
        try: t = pat.sub(rep, t)
        except: pass
    return t.replace('  ',' ').strip()

def clean_all(s_dict):
    r = dict(s_dict)
    for f in ('formula','where','theory','example','calculation','body','title','subtitle'):
        if r.get(f): r[f] = clean_math(r[f])
    if r.get('bullets'):     r['bullets']     = [clean_math(b) for b in r['bullets']]
    if r.get('left_points'): r['left_points']  = [clean_math(p) for p in r['left_points']]
    if r.get('right_points'):r['right_points'] = [clean_math(p) for p in r['right_points']]
    if r.get('headers'):     r['headers']      = [clean_math(h) for h in r['headers']]
    if r.get('rows'):
        r['rows'] = [[clean_math(c) for c in row] for row in r['rows']]
    if r.get('stats'):
        r['stats'] = [{k: clean_math(v) if isinstance(v,str) else v
                       for k,v in st2.items()} for st2 in r['stats']]
    return r

# ── Header component (matches reference design) ───────────────
def premium_header(title, T, subtitle="", slide_n=0, lecturer="", institution=""):
    """Dark full-width header with gold underline, like the reference."""
    ar = is_ar(title)
    ta = "r" if ar else "l"
    fn = smart_font(title, "Georgia") if not ar else "Amiri"
    title_sz = 28 if len(title) > 50 else (32 if len(title) > 35 else 36)
    shapes = [
        # Full dark header background
        rect("hbg", 0, 0, 13.33, 1.35 if subtitle else 1.1, T["hdr_bg"]),
        # Gold accent line below header
        rect("hln", 0, 1.35 if subtitle else 1.1, 13.33, 0.06, T["hdr_line"]),
        # Title text
        txbox("ht", 0.32, 0.06, 12.7, 1.0 if not subtitle else 0.75,
              [para(title, title_sz, bold=True, col=T["title_col"],
                    alg=ta, font=fn)]),
    ]
    if subtitle:
        shapes.append(txbox("hs", 0.32, 0.78, 12.7, 0.5,
                            [para(subtitle, 16, italic=True,
                                  col=T["sub_col"], alg=ta)]))
    if slide_n:
        shapes.append(slide_num(slide_n, T))
    shapes += footer_bar(T, lecturer=lecturer, institution=institution)
    return shapes

def white_card(n, x, y, w, h, T, left_accent=True):
    """White card with optional dark left accent stripe, like reference."""
    shapes = [rect(f"{n}bg", x, y, w, h, T["card_bg"],
                   T["card_border"], 0.5)]
    if left_accent:
        shapes.append(rect(f"{n}la", x, y, 0.07, h, T["card_left"]))
    return shapes

def native_table(headers, rows, T, x=0.25, y=1.48, w=12.83):
    """Native PPTX table with premium styling."""
    n   = len(headers)
    cw  = int(emu(w) / n)
    rh  = emu(0.44)

    def tc_h(h):
        ar = is_ar(h)
        return (f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>'
                f'<a:p><a:pPr algn="{"r" if ar else "ctr"}"/>'
                f'<a:r><a:rPr lang="{"ar-SA" if ar else "en-US"}" b="1" sz="1300" dirty="0">'
                f'<a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>'
                f'<a:latin typeface="{"Amiri" if ar else "Calibri"}"/></a:rPr>'
                f'<a:t>{xe(str(h))}</a:t></a:r></a:p></a:txBody>'
                f'<a:tcPr><a:solidFill><a:srgbClr val="{T["tbl_hdr"]}"/></a:solidFill></a:tcPr></a:tc>')

    def tc_d(v, bg):
        ar = is_ar(v)
        return (f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>'
                f'<a:p><a:pPr algn="{"r" if ar else "ctr"}"/>'
                f'<a:r><a:rPr lang="{"ar-SA" if ar else "en-US"}" sz="1150" dirty="0">'
                f'<a:solidFill><a:srgbClr val="{T["body_col"]}"/></a:solidFill>'
                f'<a:latin typeface="{"Amiri" if ar else "Calibri"}"/></a:rPr>'
                f'<a:t>{xe(str(v))}</a:t></a:r></a:p></a:txBody>'
                f'<a:tcPr><a:solidFill><a:srgbClr val="{bg}"/></a:solidFill></a:tcPr></a:tc>')

    hrow  = "".join(tc_h(h) for h in headers)
    brows = ""
    for ri, row in enumerate(rows[:18]):
        bg    = T["tbl_even"] if ri%2==0 else T["tbl_odd"]
        cells = "".join(tc_d(row[ci] if ci<len(row) else "", bg) for ci in range(n))
        brows += f'<a:tr h="{rh}">{cells}</a:tr>'

    th = rh * (len(rows[:18]) + 1)
    tbl = (f'<a:tbl><a:tblPr firstRow="1" bandRow="1"/>'
           f'<a:tblGrid>{"".join(f"<a:gridCol w=\"{cw}\"/>" for _ in range(n))}</a:tblGrid>'
           f'<a:tr h="{rh}">{hrow}</a:tr>{brows}</a:tbl>')
    return (f'<p:graphicFrame>'
            f'<p:nvGraphicFramePr><p:cNvPr id="10" name="tbl"/>'
            f'<p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr>'
            f'<p:nvPr/></p:nvGraphicFramePr>'
            f'<p:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
            f'<a:ext cx="{emu(w)}" cy="{th}"/></p:xfrm>'
            f'<a:graphic><a:graphicData '
            f'uri="http://schemas.openxmlformats.org/drawingml/2006/table">'
            f'{tbl}</a:graphicData></a:graphic></p:graphicFrame>')

# ── Slide builders — premium design ──────────────────────────

def _meta(s):
    return {
        'lecturer':    s.get('_lecturer',''),
        'institution': s.get('_institution',''),
        'snum':        s.get('slide_num',''),
    }

def s_title(s, T):
    title    = str(s.get("title",""))
    subtitle = str(s.get("subtitle",""))
    body     = str(s.get("body",""))
    ar       = is_ar(title)
    ta       = "r" if ar else "l"
    m        = _meta(s)
    tsz      = 52 if len(title) < 25 else (40 if len(title) < 40 else 32)

    shapes = [
        # Left panel — dark
        rect("lp",  0,    0,    6.0,  7.5, T["hdr_bg"]),
        # Right panel — slightly lighter
        rect("rp",  6.0,  0,    7.33, 7.5, T["card_bg"]),
        # Gold accent horizontal line in left panel
        rect("gl",  0.32, 4.8,  3.5,  0.06, T["hdr_line"]),
        # Bottom gold bar
        rect("gb",  0,    7.18, 13.33,0.32, T["hdr_line"]),
        # Institution badge top-left
        txbox("ib", 0.32, 0.22, 4.5, 0.4,
              [para(m['institution'] or "Kaabe Academic AI", 11,
                    col=T["sub_col"], bold=True)]),
        # Main title
        txbox("ti", 0.32, 1.1, 5.5, 3.4,
              [para(title, tsz, bold=True, col=T["title_col"],
                    alg=ta, font=smart_font(title,"Georgia"))]),
        # Subtitle
        txbox("su", 0.32, 4.95, 5.5, 0.8,
              [para(subtitle, 18, col=T["sub_col"], alg=ta,
                    font=smart_font(subtitle))]),
        # Lecturer / author bottom-left
        txbox("au", 0.32, 5.85, 5.5, 0.8,
              [para(m['lecturer'] or body, 14, bold=True,
                    col="FFFFFF", alg=ta)]),
        # Date / details
        txbox("dt", 0.32, 6.55, 5.5, 0.5,
              [para(body if m['lecturer'] else "", 12,
                    col=T["sub_col"], alg=ta, italic=True)]),
        # Right panel — big decorative icon
        txbox("ic", 6.5, 1.5, 6.2, 4.0,
              [para("📖", 140, alg="c")]),
        # Right panel footer text
        txbox("rf", 6.2, 6.6, 6.8, 0.5,
              [para("Kaabe Academic AI", 11,
                    col=T["card_left"], alg="c", italic=True)]),
    ]
    return slide_xml(shapes, T["hdr_bg"])

def s_section(s, T):
    """Section divider slide — like 'PART ONE' in reference."""
    title    = str(s.get("title",""))
    subtitle = str(s.get("subtitle",""))
    body     = str(s.get("body",""))
    ar       = is_ar(title)
    m        = _meta(s)
    shapes = [
        rect("bg",  0,    0, 13.33, 7.5,  T["hdr_bg"]),
        rect("gl",  0.32, 5.1, 2.5,  0.06, T["hdr_line"]),
        rect("gb",  0,    7.18,13.33,0.32, T["hdr_line"]),
        txbox("lb", 0.32, 0.5, 12.0, 0.55,
              [para(body or "PART", 14, col=T["sub_col"], bold=True,
                    alg="r" if ar else "l")]),
        txbox("ti", 0.32, 1.1, 12.0, 3.8,
              [para(title, 54, bold=True, col=T["title_col"],
                    alg="r" if ar else "l",
                    font=smart_font(title,"Georgia"))]),
        txbox("su", 0.32, 5.2, 12.0, 1.6,
              [para(subtitle, 20, col=T["sub_col"],
                    italic=True, alg="r" if ar else "l")]),
    ]
    shapes += footer_bar(T, lecturer=m['lecturer'], institution=m['institution'])
    return slide_xml(shapes, T["hdr_bg"])

def s_bullets(s, T):
    title   = str(s.get("title",""))
    bullets = s.get("bullets") or []
    m       = _meta(s)
    ar      = is_ar(title)
    shapes  = premium_header(title, T, slide_n=m['snum'],
                             lecturer=m['lecturer'],
                             institution=m['institution'])
    y_start = 1.5
    gap     = min(0.9, (5.55 / max(len(bullets), 1)))
    for i, b in enumerate(bullets[:6]):
        b    = str(b)
        b_ar = is_ar(b)
        bul  = "◆" if b_ar else "▶"
        # Card background for each bullet
        shapes += white_card(f"bc{i}", 0.25, y_start + i*gap,
                             12.83, gap-0.06, T, left_accent=True)
        shapes.append(txbox(f"bt{i}", 0.5, y_start + i*gap + 0.04,
                            12.4, gap-0.1,
                            [para(b, 17, col=T["bullet_col"],
                                  bul=bul, bold=False,
                                  font=smart_font(b))]))
    return slide_xml(shapes, T["bg"])

def s_lecture(s, T):
    title    = str(s.get("title",""))
    theory   = str(s.get("theory",""))
    formula  = str(s.get("formula",""))
    where    = str(s.get("where",""))
    example  = str(s.get("example",""))
    calc     = str(s.get("calculation",""))
    m        = _meta(s)
    ar       = is_ar(title or theory)

    shapes   = premium_header(title, T, slide_n=m['snum'],
                              lecturer=m['lecturer'],
                              institution=m['institution'])

    # Left column — theory + formula
    lx, ly, lw = 0.25, 1.5, 6.2
    shapes += white_card("lc", lx, ly, lw, 5.55, T, left_accent=True)

    ps = []
    if theory:
        lbl = "النظرية" if ar else "Theory"
        ps.append(para(lbl, 12, bold=True, col=T["card_left"],
                       alg="r" if ar else "l"))
        ps.append(para(theory, 14, col=T["body_col"],
                       font=smart_font(theory), spc=4))
        ps.append(para("", 6, col="FFFFFF"))
    if formula:
        lbl = "الصيغة" if ar else "Formula"
        ps.append(para(lbl, 12, bold=True, col=T["card_left"],
                       alg="r" if ar else "l"))
        ps.append(para(formula, 17, bold=True, col=T["hdr_bg"],
                       font="Courier New", alg="c", spc=2))
        if where:
            for part in where.replace(";",",").split(","):
                pt = part.strip()
                if len(pt) > 2:
                    ps.append(para(pt, 13, col=T["stat_lbl"],
                                   bul="•", font=smart_font(pt)))
        ps.append(para("", 6, col="FFFFFF"))
    shapes.append(txbox("lct", lx+0.15, ly+0.1, lw-0.25, 5.3, ps))

    # Right column — example + calculation
    rx, ry, rw = 6.6, 1.5, 6.48
    shapes += white_card("rc", rx, ry, rw, 5.55, T, left_accent=True)

    ps2 = []
    if example:
        lbl = "مثال رقمي" if ar else "Worked Example"
        ps2.append(para(lbl, 12, bold=True, col=T["card_left"],
                        alg="r" if ar else "l"))
        ps2.append(para(example, 14, col=T["body_col"],
                        font=smart_font(example), spc=4))
        ps2.append(para("", 6, col="FFFFFF"))
    if calc:
        lbl = "خطوات الحل" if ar else "Solution"
        ps2.append(para(lbl, 12, bold=True, col=T["card_left"],
                        alg="r" if ar else "l"))
        for step in calc.replace("\\n","\n").split("\n"):
            step = step.strip()
            if step:
                ps2.append(para(step, 15, col=T["hdr_bg"],
                                font="Courier New", bul="→", spc=3))
    shapes.append(txbox("rct", rx+0.15, ry+0.1, rw-0.25, 5.3, ps2))
    return slide_xml(shapes, T["bg"])

def s_formula(s, T):
    title   = str(s.get("title",""))
    formula = str(s.get("formula",""))
    where   = str(s.get("where",""))
    example = str(s.get("example",""))
    calc    = str(s.get("calculation",""))
    m       = _meta(s)
    ar      = is_ar(title or formula)

    shapes  = premium_header(title, T, slide_n=m['snum'],
                             lecturer=m['lecturer'],
                             institution=m['institution'])

    # Big formula box — full width, dark background
    shapes.append(rect("fb", 0.25, 1.5, 12.83, 1.6, T["formula_bg"],
                        T["hdr_line"], 1.5))
    fsz = 34 if len(formula) < 30 else (26 if len(formula) < 50 else 20)
    shapes.append(txbox("fml", 0.4, 1.55, 12.5, 1.5,
                        [para(formula, fsz, bold=True,
                              col=T["formula_col"],
                              font="Courier New", alg="c")]))

    # Where + Example left | Calculation right
    lx, ry2 = 0.25, 3.25
    shapes += white_card("wc", lx, ry2, 6.2, 3.8, T, True)
    ps = []
    if where:
        lbl = "تعريف المتغيرات" if ar else "Where:"
        ps.append(para(lbl, 13, bold=True, col=T["card_left"],
                       alg="r" if ar else "l"))
        for part in where.replace(";",",").split(","):
            pt = part.strip()
            if len(pt) > 2:
                ps.append(para(pt, 14, col=T["body_col"],
                               bul="▪", font=smart_font(pt), spc=3))
        ps.append(para("", 6, col="FFFFFF"))
    if example:
        lbl = "مثال" if ar else "Example:"
        ps.append(para(lbl, 13, bold=True, col=T["card_left"],
                       alg="r" if ar else "l"))
        ps.append(para(example, 14, col=T["body_col"],
                       font=smart_font(example)))
    shapes.append(txbox("wct", lx+0.15, ry2+0.1, 5.9, 3.6, ps))

    rx2 = 6.6
    shapes += white_card("sc", rx2, ry2, 6.48, 3.8, T, True)
    ps2 = []
    if calc:
        lbl = "خطوات الحل" if ar else "Step-by-Step Solution:"
        ps2.append(para(lbl, 13, bold=True, col=T["card_left"],
                        alg="r" if ar else "l"))
        for i, step in enumerate(calc.replace("\\n","\n").split("\n")):
            step = step.strip()
            if step:
                ps2.append(para(step, 16, bold=(i==len(calc.split("\\n"))-1),
                                col=T["hdr_bg"], font="Courier New",
                                bul="→", spc=4))
    shapes.append(txbox("sct", rx2+0.15, ry2+0.1, 6.18, 3.6, ps2))
    return slide_xml(shapes, T["bg"])

def s_two_col(s, T):
    title   = str(s.get("title",""))
    ltitle  = str(s.get("left_title",""))
    rtitle  = str(s.get("right_title",""))
    lpts    = s.get("left_points") or []
    rpts    = s.get("right_points") or []
    m       = _meta(s)
    ar      = is_ar(title)

    shapes  = premium_header(title, T, slide_n=m['snum'],
                             lecturer=m['lecturer'],
                             institution=m['institution'])

    for side, (sx, st_, pts) in enumerate([(0.25, ltitle, lpts),
                                            (6.88, rtitle, rpts)]):
        w = 6.2
        shapes.append(rect(f"ch{side}", sx, 1.5, w, 0.52, T["hdr_bg"]))
        shapes.append(rect(f"cl{side}", sx, 1.5, 0.07, 0.52, T["hdr_line"]))
        sar = is_ar(st_)
        shapes.append(txbox(f"ct{side}", sx+0.12, 1.52, w-0.18, 0.46,
                            [para(st_, 15, bold=True, col="FFFFFF",
                                  alg="r" if sar else "c",
                                  font=smart_font(st_))]))
        shapes += white_card(f"cc{side}", sx, 2.1, w, 4.95, T, True)
        ps = []
        for pt in pts[:6]:
            pt = str(pt)
            bul = "◆" if is_ar(pt) else "▶"
            ps.append(para(pt, 15, col=T["bullet_col"],
                           bul=bul, font=smart_font(pt), spc=5))
        shapes.append(txbox(f"cb{side}", sx+0.2, 2.2, w-0.3, 4.75, ps))
    return slide_xml(shapes, T["bg"])

def s_stat(s, T):
    title = str(s.get("title",""))
    stats = s.get("stats") or []
    body  = str(s.get("body",""))
    m     = _meta(s)

    shapes = premium_header(title, T, slide_n=m['snum'],
                            lecturer=m['lecturer'],
                            institution=m['institution'])

    xs = [0.25, 4.55, 8.86]
    ww = 4.05
    for i, si in enumerate(stats[:3]):
        xp  = xs[i]
        val = str(si.get("value",""))
        lbl = str(si.get("label",""))
        src = str(si.get("note",""))
        ar  = is_ar(lbl)
        # White card
        shapes += white_card(f"sc{i}", xp, 1.5, ww, 5.1, T, False)
        # Top colored accent
        shapes.append(rect(f"sa{i}", xp, 1.5, ww, 0.1, T["hdr_line"]))
        # Big value
        vsz = 64 if len(val) < 6 else (48 if len(val) < 10 else 36)
        shapes.append(txbox(f"sv{i}", xp+0.1, 1.75, ww-0.2, 2.2,
                            [para(val, vsz, bold=True,
                                  col=T["stat_val"], alg="c",
                                  font="Georgia")]))
        # Label
        shapes.append(txbox(f"sl{i}", xp+0.1, 3.95, ww-0.2, 1.3,
                            [para(lbl, 15, col=T["stat_lbl"],
                                  alg="r" if ar else "c",
                                  font=smart_font(lbl))]))
        # Source note
        if src:
            shapes.append(txbox(f"sn{i}", xp+0.1, 5.2, ww-0.2, 0.3,
                                [para(src, 10, italic=True,
                                      col=T["footer_txt"], alg="c")]))
    if body:
        shapes.append(txbox("bd", 0.32, 6.55, 12.7, 0.55,
                            [para(body, 12, italic=True,
                                  col=T["footer_txt"], alg="c")]))
    return slide_xml(shapes, T["bg"])

def s_table(s, T):
    title   = str(s.get("title",""))
    headers = s.get("headers") or []
    rows    = s.get("rows") or []
    m       = _meta(s)

    shapes  = premium_header(title, T, slide_n=m['snum'],
                             lecturer=m['lecturer'],
                             institution=m['institution'])
    if headers and rows:
        shapes.append(native_table(headers, rows, T,
                                   x=0.25, y=1.5, w=12.83))
    else:
        shapes.append(txbox("nb", 0.32, 2.2, 12.7, 1.0,
                            [para("No table data.", 16,
                                  col=T["body_col"])]))
    return slide_xml(shapes, T["bg"])

def s_quote(s, T):
    title = str(s.get("title",""))
    body  = str(s.get("body",""))
    src   = str(s.get("source",""))
    m     = _meta(s)
    ar    = is_ar(body)

    shapes = premium_header(title, T, slide_n=m['snum'],
                            lecturer=m['lecturer'],
                            institution=m['institution'])
    # Quote mark
    shapes.append(txbox("qm", 0.32, 1.5, 1.5, 2.0,
                        [para('"', 120, bold=True,
                              col=T["hdr_line"], alg="l",
                              font="Georgia")]))
    # Quote text card
    shapes += white_card("qc", 0.25, 1.5, 12.83, 4.5, T, True)
    qsz = 22 if len(body) < 150 else (18 if len(body) < 250 else 15)
    shapes.append(txbox("qt", 1.6, 1.7, 11.3, 3.8,
                        [para(body, qsz, italic=True,
                              col=T["body_col"],
                              font=smart_font(body,"Georgia"),
                              alg="r" if ar else "l")]))
    if src:
        shapes.append(txbox("qs", 0.32, 6.15, 12.7, 0.85,
                            [para("— " + src, 13,
                                  col=T["stat_lbl"],
                                  alg="r" if ar else "l",
                                  italic=True)]))
    return slide_xml(shapes, T["bg"])

def s_conclusion(s, T):
    title   = str(s.get("title","Key Takeaways"))
    bullets = s.get("bullets") or []
    m       = _meta(s)
    ar      = is_ar(title)

    shapes  = [
        rect("bg",  0, 0, 13.33, 7.5,  T["hdr_bg"]),
        rect("hln", 0, 1.1, 13.33, 0.06, T["hdr_line"]),
        txbox("ti", 0.32, 0.1, 12.7, 0.92,
              [para(title, 34, bold=True, col=T["title_col"],
                    alg="r" if ar else "l",
                    font=smart_font(title,"Georgia"))]),
        rect("gb",  0, 7.18, 13.33, 0.32, T["hdr_line"]),
    ]
    if m['snum']:
        shapes.append(slide_num(m['snum'], T))
    shapes += footer_bar(T, lecturer=m['lecturer'],
                         institution=m['institution'])

    # Two columns of bullets as white cards
    mid   = max(1, len(bullets)//2)
    left  = bullets[:mid]
    right = bullets[mid:]
    for si, pts in enumerate([left, right]):
        sx = 0.25 if si==0 else 6.88
        shapes += white_card(f"ck{si}", sx, 1.22, 6.2, 5.75, T, True)
        ps = []
        for b in pts:
            b  = str(b)
            ps.append(para(b, 16, col=T["bullet_col"],
                           bul="✓", font=smart_font(b), spc=8))
        shapes.append(txbox(f"cb{si}", sx+0.2, 1.32, 5.9, 5.55, ps))
    return slide_xml(shapes, T["hdr_bg"])

def build_slide(s, T):
    s = clean_all(s)
    if "ac2" not in T: T = dict(T)
    t = s.get("type","bullets")
    if   t == "title":        return s_title(s, T)
    elif t == "section":      return s_section(s, T)
    elif t == "lecture":      return s_lecture(s, T)
    elif t == "formula":      return s_formula(s, T)
    elif t == "two_col":      return s_two_col(s, T)
    elif t == "stat_callout": return s_stat(s, T)
    elif t == "table":        return s_table(s, T)
    elif t == "quote":        return s_quote(s, T)
    elif t == "conclusion":   return s_conclusion(s, T)
    else:                     return s_bullets(s, T)

def assemble_pptx(xmls):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        n    = len(xmls)
        ct_s = "".join(
            f'<Override PartName="/ppt/slides/slide{i+1}.xml" '
            f'ContentType="application/vnd.openxmlformats-officedocument.'
            f'presentationml.slide+xml"/>' for i in range(n))
        z.writestr("[Content_Types].xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
            '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>'
            '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>'
            f'{ct_s}</Types>')
        z.writestr("_rels/.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
            '</Relationships>')
        z.writestr("docProps/app.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
            '<Application>Kaabe Academic AI</Application></Properties>')
        z.writestr("ppt/theme/theme1.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Kaabe">'
            '<a:themeElements><a:clrScheme name="Kaabe">'
            '<a:dk1><a:sysClr lastClr="000000" val="windowText"/></a:dk1>'
            '<a:lt1><a:sysClr lastClr="FFFFFF" val="window"/></a:lt1>'
            '<a:dk2><a:srgbClr val="1A2744"/></a:dk2>'
            '<a:lt2><a:srgbClr val="F5F7FA"/></a:lt2>'
            '<a:accent1><a:srgbClr val="C8960C"/></a:accent1>'
            '<a:accent2><a:srgbClr val="1B3A2D"/></a:accent2>'
            '<a:accent3><a:srgbClr val="1E3A8A"/></a:accent3>'
            '<a:accent4><a:srgbClr val="7C3AED"/></a:accent4>'
            '<a:accent5><a:srgbClr val="DC2626"/></a:accent5>'
            '<a:accent6><a:srgbClr val="0D9488"/></a:accent6>'
            '<a:hlink><a:srgbClr val="1E3A8A"/></a:hlink>'
            '<a:folHlink><a:srgbClr val="7C3AED"/></a:folHlink>'
            '</a:clrScheme>'
            '<a:fontScheme name="Kaabe">'
            '<a:majorFont><a:latin typeface="Georgia"/><a:ea typeface="Amiri"/><a:cs typeface="Amiri"/></a:majorFont>'
            '<a:minorFont><a:latin typeface="Calibri"/><a:ea typeface="Amiri"/><a:cs typeface="Amiri"/></a:minorFont>'
            '</a:fontScheme>'
            '<a:fmtScheme name="Kaabe">'
            '<a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>'
            '<a:lnStyleLst>'
            '<a:ln w="6350"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '<a:ln w="12700"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '<a:ln w="19050"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '</a:lnStyleLst>'
            '<a:effectStyleLst>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '</a:effectStyleLst>'
            '<a:bgFillStyleLst>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '</a:bgFillStyleLst>'
            '</a:fmtScheme></a:themeElements></a:theme>')
        z.writestr("ppt/slideMasters/slideMaster1.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            ' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            ' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>'
            '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
            '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '</p:spTree></p:cSld>'
            '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1"'
            ' accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5"'
            ' accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
            '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>'
            '<p:txStyles><p:titleStyle><a:lstStyle/></p:titleStyle>'
            '<p:bodyStyle><a:lstStyle/></p:bodyStyle>'
            '<p:otherStyle><a:lstStyle/></p:otherStyle></p:txStyles>'
            '</p:sldMaster>')
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>'
            '</Relationships>')
        z.writestr("ppt/slideLayouts/slideLayout1.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            ' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            ' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" type="blank">'
            '<p:cSld name="Blank"><p:spTree>'
            '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
            '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '</p:spTree></p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>')
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>'
            '</Relationships>')
        ids = "\n".join(f'<p:sldId id="{256+i}" r:id="rId{i+3}"/>' for i in range(n))
        prs_rels = "\n".join(
            f'<Relationship Id="rId{i+3}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i+1}.xml"/>'
            for i in range(n))
        for i, xml in enumerate(xmls):
            z.writestr(f"ppt/slides/slide{i+1}.xml", xml)
            z.writestr(f"ppt/slides/_rels/slide{i+1}.xml.rels",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
                '</Relationships>')
        z.writestr("ppt/presentation.xml",
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            f' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            f' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
            f' saveSubsetFonts="1">'
            f'<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
            f'<p:sldIdLst>{ids}</p:sldIdLst>'
            f'<p:sldSz cx="{SW}" cy="{SH}" type="custom"/>'
            f'<p:notesSz cx="{emu(7.5)}" cy="{emu(10)}"/>'
            f'</p:presentation>')
        z.writestr("ppt/_rels/presentation.xml.rels",
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            f'<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
            f'<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>'
            f'{prs_rels}</Relationships>')
    buf.seek(0)
    return buf.read()


for k, v in {
    "tool":"slides","pdf_b64":None,"filename":"",
    "chat":[],"fc_idx":0,"fc_show":False,
    "mcq_data":None,"sum_data":None,"exam_data":None,"fc_data":None,
    "exam_sections":[
        {"name":"Section A","name_ar":"القسم أ","type":"mcq",         "marks":20,"num_q":10,"desc":"Multiple choice questions","desc_ar":"أسئلة الاختيار من متعدد"},
        {"name":"Section B","name_ar":"القسم ب","type":"short_answer","marks":30,"num_q":5, "desc":"Short answer questions","desc_ar":"أسئلة الإجابة القصيرة"},
        {"name":"Section C","name_ar":"القسم ج","type":"long_answer", "marks":30,"num_q":3, "desc":"Long answer questions","desc_ar":"أسئلة الإجابة المطولة"},
    ]
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    # ── Language first — everything else depends on it ──────
    st.markdown("### 🌐 Language")
    lang_mode = st.radio("", ["🇬🇧  English", "🇸🇦  Arabic"], label_visibility="collapsed")
    ar_only   = lang_mode == "🇸🇦  Arabic"
    show_ar   = ar_only  # alias used throughout UI
    st.markdown("---")

    # ── API Key ──────────────────────────────────────────────
    st.markdown("### 🔑 " + ("مفتاح API — Gemini" if ar_only else "Gemini API Key"))
    st.markdown(
        '<div class="sbox">' +
        ("مجاني على " if ar_only else "Free at ") + '<a href="https://aistudio.google.com/app/apikey" target="_blank" style="color:#60a5fa">aistudio.google.com</a>' + ("</div>" if ar_only else "<br>No credit card needed</div>"),
        unsafe_allow_html=True)
    api_key = st.text_input("", "", type="password", placeholder="AIzaSy...", label_visibility="collapsed")
    st.markdown("---")

    # ── Upload ───────────────────────────────────────────────
    st.markdown("### 📄 " + ("رفع ملف PDF" if ar_only else "Upload PDF"))
    uploaded = st.file_uploader("", type=["pdf"], label_visibility="collapsed")
    if uploaded:
        b64 = base64.standard_b64encode(uploaded.getvalue()).decode()
        st.session_state.pdf_b64 = b64
        st.session_state.filename = uploaded.name
        kb = len(uploaded.getvalue()) // 1024
        st.markdown(
            f'<div style="background:#071a0e;border:1px solid #14532d;border-radius:8px;padding:.55rem .9rem;font-size:.78rem;color:#4ade80">' +
            f"✓ {uploaded.name}<br>" +
            f'<span style="color:#5a7099">{kb} KB</span></div>',
            unsafe_allow_html=True)
    st.markdown("---")

    # ── Theme ────────────────────────────────────────────────
    st.markdown("### 🎨 " + ("سمة الشرائح" if ar_only else "Slide Theme"))
    sel_theme = st.selectbox("", list(THEMES.keys()), label_visibility="collapsed")
    st.markdown("---")

    # ── Settings ─────────────────────────────────────────────
    st.markdown("### ⚙️ " + ("الإعدادات" if ar_only else "Settings"))
    num_slides  = st.slider("Slides" if not ar_only else "عدد الشرائح",  6, 20, 10)
    num_mcq     = st.slider("MCQ Qs" if not ar_only else "عدد الأسئلة",  5, 30, 15)
    num_fc      = st.slider("Flashcards" if not ar_only else "البطاقات",  5, 25, 12)
    difficulty  = st.selectbox(
        "Exam difficulty" if not ar_only else "مستوى الاختبار",
        ["Easy","Medium","Hard","Mixed"] if not ar_only else ["سهل","متوسط","صعب","مختلط"])
    course_name = st.text_input(
        "Course" if not ar_only else "اسم المادة",
        placeholder="e.g. BBA Mathematics" if not ar_only else "مثال: الرياضيات")
    institution = st.text_input(
        "Institution" if not ar_only else "المؤسسة",
        placeholder="e.g. University of Somalia" if not ar_only else "مثال: جامعة الصومال")
    lecturer    = st.text_input(
        "Lecturer" if not ar_only else "اسم المحاضر",
        placeholder="e.g. Dr. Ahmed" if not ar_only else "مثال: د. أحمد")
    focus_topic = st.text_input(
        "Focus topic" if not ar_only else "موضوع التركيز",
        placeholder="e.g. probability, forces" if not ar_only else "مثال: الاحتمالات، القوى")

# ══════════════════════════════════════════════════════════════
# HERO
# ══════════════════════════════════════════════════════════════
fn = st.session_state.filename
if ar_only:
    _hero_title    = "كعبه"
    _hero_subtitle = "منصة الذكاء الاصطناعي الأكاديمية"
    _hero_desc     = "شرائح · أسئلة · اختبار · ملخص · بطاقات · معلم ذكي"
    _no_pdf        = "لا يوجد ملف"
    _lang_pill     = "عربي"
else:
    _hero_title    = "Kaabe"
    _hero_subtitle = "Academic AI Platform"
    _hero_desc     = "PDF → Slides · MCQ · Exam · Summary · Flashcards · AI Tutor"
    _no_pdf        = "No PDF"
    _lang_pill     = "English"

st.markdown(f"""
<div class="hero">
  <div class="hero-ico">🎓</div>
  <div>
    <h1>{_hero_title}</h1>
    <p style="font-size:.95rem;color:#4a9ede;margin:0 0 .2rem;{"font-family:'Amiri',serif;direction:rtl;" if ar_only else ""}">{_hero_subtitle}</p>
    <p>{_hero_desc}</p>
  </div>
  <div class="hero-right">
    <span class="pill">📄 <b>{(fn[:20]+"…") if len(fn)>22 else fn or _no_pdf}</b></span>
    <span class="pill">🌐 <b>{_lang_pill}</b></span>
    <span class="pill">🎨 <b>{sel_theme}</b></span>
  </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# TOOL NAV
# ══════════════════════════════════════════════════════════════
TOOLS = [
    ("slides",     "📊", "Lecture Slides",  "شرائح المحاضرة"),
    ("mcq",        "❓", "MCQ Generator",   "أسئلة متعددة"),
    ("exam",       "📝", "Exam Paper",      "ورقة اختبار"),
    ("summary",    "📋", "Smart Summary",   "ملخص ذكي"),
    ("flashcards", "🃏", "Flashcards",      "بطاقات دراسية"),
    ("qa",         "💬", "AI Tutor",        "معلم ذكي"),
]
tc = st.columns(len(TOOLS))
for i, (tid, ico, en_l, ar_l) in enumerate(TOOLS):
    with tc[i]:
        lbl = f"{ico} {ar_l}" if ar_only else f"{ico} {en_l}"
        if st.button(lbl, key=f"t_{tid}", use_container_width=True,
                     type="primary" if st.session_state.tool == tid else "secondary"):
            st.session_state.tool = tid; st.rerun()
st.markdown("---")

# ── Helpers ───────────────────────────────────────────────────
def check_ready():
    if not api_key:
        st.warning("🔑 أدخل مفتاح Gemini في الشريط الجانبي." if ar_only else "🔑 Enter your Gemini API key in the sidebar.")
        return False
    if not st.session_state.pdf_b64:
        st.warning("📄 ارفع ملف PDF من الشريط الجانبي." if ar_only else "📄 Upload a PDF in the sidebar.")
        return False
    return True

def prog(se, pe, msg, pct):
    se.markdown(f'<div style="text-align:center;font-size:.86rem;color:#5a7099;margin:.35rem 0">{msg}</div>', unsafe_allow_html=True)
    pe.markdown(f'<div class="pb"><div class="pf" style="width:{pct}%"></div></div>', unsafe_allow_html=True)

def lang_instr():
    if ar_only: return "Provide ALL content in Arabic only. Every field must be in Arabic."
    return "Provide all content in English only."

tool = st.session_state.tool

# ══════════════════════════════════════════════════════════════
# 1 · LECTURE SLIDES
# ══════════════════════════════════════════════════════════════
if tool == "slides":
    st.markdown("## 📊 " + ("شرائح المحاضرة" if ar_only else "Lecture Slides"))
    c1, c2 = st.columns([2, 1])
    with c1:
        pres_style = st.selectbox("Style", ["University Lecture","Research Paper","Technical Report","Business Analysis"])
        incl_f = st.checkbox("Extract formulas & equations", value=True)
        incl_e = st.checkbox("Include worked examples",      value=True)
        incl_t = st.checkbox("Extract tables (real tables)", value=True)
    with c2:
        if ar_only:
            st.markdown('<div class="sbox"><b>أنواع الشرائح:</b><br>📖 نظرية<br>📐 صيغة رياضية<br>✏️ مثال محلول<br>🔢 خطوات الحساب<br>📊 جدول حقيقي<br>🔄 عمودان<br>📈 إحصائيات<br>✓ الخلاصة</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="sbox"><b>Slide types generated:</b><br>📖 Theory explanation<br>📐 Formula + variables<br>✏️ Worked example<br>🔢 Step-by-step calculation<br>📊 Native table<br>🔄 Two-column comparison<br>📈 Stats callout<br>✓ Conclusion</div>', unsafe_allow_html=True)

    # ── Custom prompt ─────────────────────────────────────────
    st.markdown("---")
    if ar_only:
        st.markdown("### 🎯 تعليمات مخصصة (اختياري)")
        st.markdown('<div style="font-size:.8rem;color:#5a7099;margin-bottom:.4rem">أخبر الذكاء الاصطناعي بالضبط ما تريد التركيز عليه في هذه الشرائح.</div>', unsafe_allow_html=True)
        custom_prompt = st.text_area("",
            placeholder="مثال: ركز على المتوسط الحسابي وطريقة الوسط المفترض مع أمثلة رقمية مفصلة...",
            height=110, label_visibility="collapsed", key="slides_cp")
    else:
        st.markdown("### 🎯 Custom Instructions (optional)")
        st.markdown('<div style="font-size:.8rem;color:#5a7099;margin-bottom:.4rem">Tell the AI exactly what to focus on, what to include or skip, or any specific requirements for these slides.</div>', unsafe_allow_html=True)
        custom_prompt = st.text_area("",
            placeholder="Example: Focus only on the arithmetic mean and assumed mean method. Include all worked examples with full step-by-step solutions. Skip the revision questions slides...",
            height=110, label_visibility="collapsed", key="slides_cp")

    if st.button("✨ " + ("توليد الشرائح" if ar_only else "Generate Slides"), type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        se = st.empty(); pe = st.empty()
        try:
            prog(se, pe, "🧠 AI reading PDF…", 20)
            fi = f"Focus on: {focus_topic}." if focus_topic else ""
            ci = f"Course: {course_name}." if course_name else ""
            cp = f"\n\nSPECIAL INSTRUCTIONS FROM LECTURER (follow these exactly):\n{custom_prompt.strip()}" if custom_prompt and custom_prompt.strip() else ""
            # Language-specific labels for the prompt
            if ar_only:
                type_labels = {
                    "title":        "عنوان (صفحة العنوان فقط)",
                    "bullets":      "نقاط (حقائق ومعلومات رئيسية)",
                    "lecture":      "محاضرة (نظرية + صيغة + مثال + حساب)",
                    "formula":      "صيغة (معادلة رياضية + مثال محلول)",
                    "two_col":      "عمودان (مقارنة أو تصنيف)",
                    "stat_callout": "إحصائيات (أرقام وبيانات بارزة)",
                    "table":        "جدول (بيانات منظمة)",
                    "conclusion":   "خلاصة (النقاط الرئيسية والتوصيات)",
                }
                lang_note = "اكتب جميع النصوص باللغة العربية فقط. استخدم المصطلحات الأكاديمية الصحيحة."
                title_lbl      = "العنوان"
                subtitle_lbl   = "العنوان الفرعي"
                theory_lbl     = "الشرح النظري"
                formula_lbl    = "الصيغة الرياضية"
                where_lbl      = "تعريف المتغيرات"
                example_lbl    = "مثال رقمي"
                calc_lbl       = "خطوات الحل"
                bullets_lbl    = "النقاط الرئيسية"
                conc_title     = "الخلاصة والتوصيات"
                author_lbl     = "اسم المحاضر / المؤلف"
            else:
                type_labels = {
                    "title":        "title (cover slide only)",
                    "bullets":      "bullets (key facts and information)",
                    "lecture":      "lecture (theory + formula + example + calculation)",
                    "formula":      "formula (equation + worked example)",
                    "two_col":      "two_col (comparison or classification)",
                    "stat_callout": "stat_callout (key numbers and statistics)",
                    "table":        "table (structured data)",
                    "conclusion":   "conclusion (takeaways and recommendations)",
                }
                lang_note      = "Write ALL text in English only."
                title_lbl      = "title"
                subtitle_lbl   = "subtitle"
                theory_lbl     = "theory explanation"
                formula_lbl    = "exact formula"
                where_lbl      = "variable definitions"
                example_lbl    = "numerical example"
                calc_lbl       = "step-by-step solution"
                bullets_lbl    = "key points"
                conc_title     = "Key Takeaways"
                author_lbl     = "author/lecturer name"


            # ── Language & context ────────────────────────────────
            lang_ar  = ar_only
            lang_txt = (
                "Write EVERY word in Arabic only (اللغة العربية فقط). "
                "Titles, bullets, theory, formulas, examples — all Arabic."
                if lang_ar else "Write everything in English only."
            )
            ci = f"Course: {course_name}." if course_name else ""
            fi = f"Focus on: {focus_topic}." if focus_topic else ""
            # Custom lecturer prompt — this is the most important instruction
            cp_raw   = (custom_prompt or "").strip()
            has_cp   = bool(cp_raw)
            cp_block = f"\n\nLECTURER CUSTOM INSTRUCTIONS (highest priority — follow exactly):\n{cp_raw}" if has_cp else ""

            # ── STEP 1: Extract document content ─────────────────
            prog(se, pe, ("🧠 قراءة المستند…" if lang_ar else "🧠 Reading document…"), 15)

            # If lecturer gave a custom prompt, extract ONLY the relevant parts
            if has_cp:
                focus_instruction = f"""The lecturer has given these specific instructions:
{cp_raw}

Extract ONLY the content from the PDF that is relevant to these instructions.
Ignore unrelated sections."""
            else:
                focus_instruction = "Extract ALL content from the PDF thoroughly."

            ext_prompt = f"""You are a document analysis expert.
{focus_instruction}
{ci} {fi}
{lang_txt}

MATH RULES — critical:
- NEVER write LaTeX like $\\bar{{x}}$ or \\frac{{}}{{}} — PowerPoint cannot render it
- Write math as clean Unicode: x̄ = Σx / n
- Fractions: (numerator) / (denominator)
- Use Unicode symbols: x̄ Σ √ ² ³ ≤ ≥ ≠ ± × ÷ → ≈ μ σ
- Subscripts: xi fi mi (NOT x_i or x_{{i}})

Return content in this EXACT format (no markdown):

DOC_TITLE: [title]
DOC_SUBJECT: [subject]
DOC_AUTHOR: [author or blank]

SECTION: [heading]
CONTENT: [full content — all facts, numbers, definitions verbatim]
FORMULAS: [formulas as plain Unicode, one per line]
KEYPOINTS: [key points, one per line]

Repeat SECTION block for every relevant section."""

            raw_ext = call_gemini(api_key, ext_prompt, st.session_state.pdf_b64, tokens=6000, json_mode=False)

            # Parse extraction
            doc_title = ""; doc_subject = ""; doc_author = ""
            sections  = []; cur_sec = None; last_key = ""
            for line in raw_ext.splitlines():
                line = line.strip()
                if not line: continue
                if line.startswith("DOC_TITLE:"):    doc_title   = line[10:].strip()
                elif line.startswith("DOC_SUBJECT:"): doc_subject = line[12:].strip()
                elif line.startswith("DOC_AUTHOR:"):  doc_author  = line[11:].strip()
                elif line.startswith("SECTION:"):
                    if cur_sec: sections.append(cur_sec)
                    cur_sec = {"heading": line[8:].strip(), "content":"", "formulas":[], "keypoints":[]}
                    last_key = "heading"
                elif line.startswith("CONTENT:") and cur_sec:
                    cur_sec["content"] = line[8:].strip(); last_key = "content"
                elif line.startswith("FORMULAS:") and cur_sec:
                    v = line[9:].strip()
                    if v: cur_sec["formulas"].append(v)
                    last_key = "formulas"
                elif line.startswith("KEYPOINTS:") and cur_sec:
                    v = line[10:].strip()
                    if v: cur_sec["keypoints"].append(v)
                    last_key = "keypoints"
                elif cur_sec:
                    # continuation — append to last field
                    if last_key == "content": cur_sec["content"] += " " + line
                    elif last_key == "formulas": cur_sec["formulas"].append(line)
                    elif last_key == "keypoints": cur_sec["keypoints"].append(line)
            if cur_sec: sections.append(cur_sec)

            # Build compact rich summary
            doc_summary = f"Document: {doc_title}\nSubject: {doc_subject}\n\n"
            for sec in sections:
                doc_summary += f"=== {sec['heading']} ===\n"
                doc_summary += sec['content'] + "\n"
                for f2 in sec.get("formulas",[]):
                    if f2: doc_summary += f"FORMULA: {f2}\n"
                for kp in sec.get("keypoints",[]):
                    if kp: doc_summary += f"• {kp}\n"
                doc_summary += "\n"
            doc_summary = doc_summary[:12000]

            prog(se, pe, ("✅ تم الاستخراج — توليد الشرائح…" if lang_ar else "✅ Extracted — generating slides…"), 38)

            # ── STEP 2: Generate slides as plain text ─────────────
            slide_count = num_slides

            # Build the user intent section prominently
            if has_cp:
                intent_block = f"""
╔══════════════════════════════════════════════════╗
║  LECTURER INSTRUCTIONS — HIGHEST PRIORITY        ║
║  Follow these EXACTLY. They override defaults.   ║
╠══════════════════════════════════════════════════╣
{cp_raw}
╚══════════════════════════════════════════════════╝

These instructions define WHAT topics to cover, WHICH slides to make,
and HOW to structure the content. Follow them precisely."""
            else:
                intent_block = "Cover all major topics from the document systematically."

            slides_prompt = f"""You are an expert university professor creating a PowerPoint presentation.
{lang_txt}
{ci}

{intent_block}

DOCUMENT CONTENT (use ONLY this data — no invention):
{doc_summary}

TASK: Create exactly {slide_count} slides.
- Slide 1: ALWAYS type "title"
- Slide {slide_count}: ALWAYS type "conclusion"
- Middle slides: choose types that best match the content and lecturer instructions
- If the lecturer asked for specific topics, dedicate slides to those topics first

AVAILABLE SLIDE TYPES:
- bullets    → 5 key facts (use for introductions and overviews)
- lecture    → theory + formula + example + step-by-step calculation (use for concepts with math)
- formula    → equation hero box + variable definitions + worked example (use for pure formulas)
- two_col    → side-by-side comparison with 4 points each (use for comparisons)
- table      → data table with headers and rows (use for tabular data)
- stat_callout → 3 key statistics (use for numerical highlights)
- conclusion → final takeaways with checkmarks

MATH RULES — critical — PowerPoint cannot render LaTeX:
- NEVER write: $\\bar{{x}}$ or \\frac{{}}{{}} or \\sum_{{}} or any backslash commands
- ALWAYS write: x̄ = Σx / n  (clean Unicode)
- Fractions: (top) / (bottom)
- Unicode: x̄ X̄ Σ √ ² ³ ≤ ≥ ≠ ± × ÷ → ≈

QUALITY RULES:
- Every field must contain REAL content from the document — never leave placeholder text
- Every lecture/formula slide MUST have a real numerical example with full calculation steps
- Bullets must be specific facts with real numbers — not vague descriptions
- Table slides must have real data from the document with exact values

OUTPUT FORMAT — use this EXACT structure, slides separated by ===:

SLIDE_NUM: 1
TYPE: title
TITLE: [exact document title]
SUBTITLE: [subject or course name]
BODY: [author — year if found]
===
SLIDE_NUM: 2
TYPE: bullets
TITLE: [real topic title]
B1: [specific real fact with data]
B2: [specific real fact]
B3: [specific real fact]
B4: [specific real fact]
B5: [specific real fact]
===
SLIDE_NUM: 3
TYPE: lecture
TITLE: [concept name]
THEORY: [clear academic explanation of the concept]
FORMULA: [formula in clean Unicode e.g. x̄ = Σx / n]
WHERE: [var1 = full meaning, var2 = full meaning]
EXAMPLE: [specific numerical example from document]
CALC1: [step 1 with values substituted]
CALC2: [step 2]
CALC3: [final answer with units]
===
SLIDE_NUM: 4
TYPE: formula
TITLE: [formula name]
FORMULA: [formula in clean Unicode]
WHERE: [var1 = meaning, var2 = meaning, var3 = meaning]
EXAMPLE: [numerical example]
CALC1: [step 1]
CALC2: [step 2]
CALC3: [answer]
===
SLIDE_NUM: 5
TYPE: two_col
TITLE: [comparison title]
LEFT_TITLE: [left heading]
L1: [left point 1]
L2: [left point 2]
L3: [left point 3]
L4: [left point 4]
RIGHT_TITLE: [right heading]
R1: [right point 1]
R2: [right point 2]
R3: [right point 3]
R4: [right point 4]
===
SLIDE_NUM: 6
TYPE: table
TITLE: [table title]
H1: [col 1 name]
H2: [col 2 name]
H3: [col 3 name]
ROW: value1 | value2 | value3
ROW: value1 | value2 | value3
ROW: value1 | value2 | value3
===
SLIDE_NUM: 7
TYPE: stat_callout
TITLE: [statistics title]
STAT1_VAL: [exact value]
STAT1_LBL: [what it means]
STAT2_VAL: [exact value]
STAT2_LBL: [what it means]
STAT3_VAL: [exact value]
STAT3_LBL: [what it means]
BODY: [supporting context]
===
SLIDE_NUM: {slide_count}
TYPE: conclusion
TITLE: [conclusion title]
B1: [key takeaway 1]
B2: [key takeaway 2]
B3: [key takeaway 3]
B4: [key formula or method learned]
B5: [practical application]
===

GENERATE ALL {slide_count} SLIDES NOW.
Replace every [bracket] with real content. No placeholders allowed."""

            prog(se, pe, ("📝 توليد الشرائح…" if lang_ar else "📝 Generating slides…"), 52)
            raw_slides = call_gemini(api_key, slides_prompt, tokens=8000, json_mode=False)

            # ── STEP 3: Parse plain text into slide dicts ─────────
            prog(se, pe, ("🔧 معالجة الشرائح…" if lang_ar else "🔧 Processing slides…"), 78)

            def parse_slides_text(raw):
                slides = []
                blocks = raw.split("===")
                for block in blocks:
                    block = block.strip()
                    if not block: continue
                    lines = block.splitlines()
                    s = {}
                    calc_steps = []
                    left_pts  = []
                    right_pts = []
                    rows      = []
                    bullets   = []
                    hdrs      = []
                    stats     = []
                    for line in lines:
                        line = line.strip()
                        if not line: continue
                        if ":" not in line: continue
                        key, _, val = line.partition(":")
                        key = key.strip().upper()
                        val = val.strip()
                        if   key == "SLIDE_NUM":   s["slide_num"] = int(val) if val.isdigit() else len(slides)+1
                        elif key == "TYPE":        s["type"]      = val.lower()
                        elif key == "TITLE":       s["title"]     = val
                        elif key == "SUBTITLE":    s["subtitle"]  = val
                        elif key == "BODY":        s["body"]      = val
                        elif key == "THEORY":      s["theory"]    = val
                        elif key == "FORMULA":     s["formula"]   = val
                        elif key == "WHERE":       s["where"]     = val
                        elif key == "EXAMPLE":     s["example"]   = val
                        elif key.startswith("CALC"):  calc_steps.append(val)
                        elif key == "LEFT_TITLE":  s["left_title"]  = val
                        elif key == "RIGHT_TITLE": s["right_title"] = val
                        elif key.startswith("L") and key[1:].isdigit(): left_pts.append(val)
                        elif key.startswith("R") and key[1:].isdigit(): right_pts.append(val)
                        elif key.startswith("B") and key[1:].isdigit(): bullets.append(val)
                        elif key.startswith("H") and key[1:].isdigit(): hdrs.append(val)
                        elif key == "ROW":
                            rows.append([c.strip() for c in val.split("|")])
                        elif key.startswith("STAT") and key.endswith("_VAL"):
                            idx = key[4:-4]
                            while len(stats) < int(idx): stats.append({})
                            stats[int(idx)-1]["value"] = val
                        elif key.startswith("STAT") and key.endswith("_LBL"):
                            idx = key[4:-4]
                            while len(stats) < int(idx): stats.append({})
                            stats[int(idx)-1]["label"] = val
                        elif key.startswith("STAT") and key.endswith("_NOTE"):
                            idx = key[4:-6]
                            while len(stats) < int(idx): stats.append({})
                            stats[int(idx)-1]["note"] = val

                    if calc_steps: s["calculation"] = "\n".join(calc_steps)
                    if left_pts:   s["left_points"]  = left_pts
                    if right_pts:  s["right_points"] = right_pts
                    if bullets:    s["bullets"]       = bullets
                    if hdrs:       s["headers"]       = hdrs
                    if rows:       s["rows"]          = rows
                    if stats:      s["stats"]         = [x for x in stats if x]

                    if s.get("type") and s.get("title"):
                        slides.append(s)
                return slides

            all_slides = parse_slides_text(raw_slides)

            # Ensure slide_num sequential
            for i, sl in enumerate(all_slides):
                if "slide_num" not in sl:
                    sl["slide_num"] = i + 1

            # If we got fewer slides than requested, pad with content from doc
            if len(all_slides) < slide_count:
                existing_nums = {s["slide_num"] for s in all_slides}
                for i in range(1, slide_count + 1):
                    if i not in existing_nums:
                        sec = sections[(i-1) % len(sections)] if sections else {}
                        bullets_fb = sec.get("keypoints", []) or [sec.get("content","")[:80]]
                        all_slides.append({
                            "slide_num": i,
                            "type": "conclusion" if i == slide_count else "bullets",
                            "title": sec.get("heading","") or (doc_title if i==1 else f"Topic {i}"),
                            "bullets": bullets_fb[:5] or ["See document for details"]
                        })
                all_slides.sort(key=lambda x: x.get("slide_num", 0))

            plan = {"title": doc_title, "subtitle": doc_subject, "author": doc_author, "slides": all_slides}

            # ── Build PPTX ────────────────────────────────────────
            T    = THEMES[sel_theme]
            all_s = plan["slides"]
            # Inject lecturer/institution into every slide for footer
            for _s in all_s:
                _s["_lecturer"]    = lecturer or ""
                _s["_institution"] = institution or ""
            prog(se, pe, f"🎨 {'بناء' if lang_ar else 'Building'} {len(all_s)} {'شرائح' if lang_ar else 'slides'}…", 88)
            xmls = [build_slide(s, T) for s in all_s]
            prog(se, pe, "💾 Assembling…", 96)
            pptx_bytes = assemble_pptx(xmls)
            se.empty(); pe.empty()
            st.success(f"✅ {len(xmls)} " + ("شريحة جاهزة!" if lang_ar else "slides ready!"))
            safe_n = re.sub(r"[^a-zA-Z0-9_\- ]","", doc_title)[:40].strip().replace(" ","_") or "kaabe_slides"
            st.download_button(
                "⬇️ " + ("تنزيل الشرائح" if lang_ar else "Download Slides (.pptx)"),
                data=pptx_bytes,
                file_name=f"{safe_n}.pptx",
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                use_container_width=True
            )
            with st.expander("📋 " + ("مخطط الشرائح" if lang_ar else "Slide outline")):
                for s in all_s:
                    st.markdown(f"**{s.get('slide_num')}. {s.get('title','')}** `{s.get('type','')}`")
                    for b in s.get("bullets",[]): st.markdown(f"  - {b}")

        except Exception as e:
            se.empty(); pe.empty(); st.error(str(e))

# ══════════════════════════════════════════════════════════════
# 2 · MCQ
# ══════════════════════════════════════════════════════════════
elif tool == "mcq":
    st.markdown("## ❓ " + ("أسئلة متعددة" if ar_only else "MCQ Generator"))
    c1, c2, c3 = st.columns(3)
    with c1: mcq_diff = st.selectbox("Difficulty", ["Easy","Medium","Hard","Mixed"])
    with c2: mcq_type = st.selectbox("Type", ["Conceptual","Calculation-based","Mixed"])
    with c3: show_ans = st.checkbox("Show answers & explanations", value=True)

    st.markdown("---")
    if ar_only:
        st.markdown("### 🎯 تعليمات مخصصة (اختياري)")
        mcq_cp = st.text_area("", placeholder="مثال: ركز على أسئلة الحساب فقط مع أمثلة رقمية من الوثيقة...", height=90, label_visibility="collapsed", key="mcq_cp")
    else:
        st.markdown("### 🎯 Custom Instructions (optional)")
        mcq_cp = st.text_area("", placeholder="Example: Focus only on calculation questions. Include numerical examples. Test understanding of the mean and median formulas...", height=90, label_visibility="collapsed", key="mcq_cp")

    if st.button("🎯 " + ("توليد الأسئلة" if ar_only else "Generate MCQ"), type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        se = st.empty(); pe = st.empty()
        try:
            prog(se, pe, "🧠 Generating questions…", 35)
            fi  = f"Focus on: {focus_topic}." if focus_topic else ""
            mcp = f"\n\nLECTURER INSTRUCTIONS (highest priority):\n{mcq_cp.strip()}" if mcq_cp and mcq_cp.strip() else ""
            prompt = f"""You are a university examiner. Create {num_mcq} MCQ questions. Difficulty: {mcq_diff}. Type: {mcq_type}. {fi}
{lang_instr()}
RULES: NEVER say "from the document" — write standalone academic questions.{mcp}
Each question: 4 options A/B/C/D, exactly one correct answer.
Return raw JSON only:
{{"subject":"...","subject_ar":"...","questions":[
{{"num":1,"question":"...?","question_ar":"...?","options":{{"A":"...","B":"...","C":"...","D":"..."}},"options_ar":{{"A":"...","B":"...","C":"...","D":"..."}},"correct":"A","explanation":"Why A is correct.","explanation_ar":"لماذا A صحيح.","difficulty":"{mcq_diff}","topic":"...","topic_ar":"..."}}
]}}
Generate exactly {num_mcq} questions covering all major topics."""
            raw  = call_gemini(api_key, prompt, st.session_state.pdf_b64, tokens=8000)
            prog(se, pe, "✅ Done!", 90)
            data = safe_parse(raw)
            st.session_state.mcq_data = data
            se.empty(); pe.empty()
        except Exception as e:
            se.empty(); pe.empty(); st.error(str(e))

    if st.session_state.mcq_data:
        data = st.session_state.mcq_data
        qs   = data.get("questions", [])
        subj = data.get("subject",""); subj_ar = data.get("subject_ar","")
        st.markdown(f'<div style="margin-bottom:.9rem"><span class="pill">📚 <b>{subj}{" | "+subj_ar if subj_ar and show_ar else ""}</b></span><span class="pill">❓ <b>{len(qs)}</b> questions</span></div>', unsafe_allow_html=True)
        docx = make_mcq_docx(data, show_ans, ar_only)
        st.download_button("⬇️ " + ("تنزيل الأسئلة" if ar_only else "Download MCQ (.docx)"), data=docx, file_name="kaabe_mcq.docx",
                           mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                           use_container_width=True)
        for q in qs:
            corr = q.get("correct","")
            st.markdown(
                f'<div class="mcq-wrap">'
                f'<div style="display:flex;justify-content:space-between;margin-bottom:.38rem">'
                f'<span style="font-size:.69rem;color:#2563eb;font-weight:700">Q{q.get("num","")} · {q.get("topic","")}'
                f'{" | "+q.get("topic_ar","") if q.get("topic_ar") and show_ar else ""}</span>'
                f'<span style="font-size:.69rem;background:#0c1e33;border:1px solid #1e3a6a;border-radius:20px;padding:1px 7px;color:#7ab3d4">{q.get("difficulty","")}</span>'
                f'</div>'
                f'<div class="mcq-q">{q.get("question","")}</div>'
                f'{"<div class=\"mcq-ar\">"+q.get("question_ar","")+"</div>" if q.get("question_ar") and show_ar else ""}',
                unsafe_allow_html=True)
            opts_ar = q.get("options_ar", {})
            for k, v in q.get("options",{}).items():
                cls = "ok" if show_ans and k == corr else ""
                ar_opt = opts_ar.get(k,"")
                st.markdown(
                    f'<div class="mcq-opt {cls}"><span class="mcq-ltr">{k}</span>'
                    f'{v}{" | "+ar_opt if ar_opt and show_ar else ""}</div>',
                    unsafe_allow_html=True)
            if show_ans and q.get("explanation"):
                exp_ar = q.get("explanation_ar","")
                st.markdown(
                    f'<div class="mcq-exp">💡 {q["explanation"]}'
                    f'{"<br><span style=\"font-family:Amiri,serif;direction:rtl;display:block;text-align:right\">"+exp_ar+"</span>" if exp_ar and show_ar else ""}'
                    f'</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# 3 · EXAM PAPER
# ══════════════════════════════════════════════════════════════
elif tool == "exam":
    st.markdown("## 📝 " + ("ورقة الاختبار" if ar_only else "Exam Paper"))
    st.markdown('<div class="card"><div class="ctitle">🏗️ Build Your Exam Structure | بناء هيكل الاختبار</div><div style="font-size:.8rem;color:#5a7099">Add sections and choose the question type for each. AI will generate real questions matching your structure.</div></div>', unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    with c1: exam_dur  = st.selectbox("Duration",    ["30 min","1 hour","1.5 hours","2 hours","2.5 hours","3 hours"])
    with c2: total_mks = st.selectbox("Total marks", ["25","50","60","80","100","120"])
    with c3: exam_diff2= st.selectbox("Difficulty",  ["Easy","Medium","Hard","Mixed"])
    with c4: incl_ms   = st.checkbox("Include mark scheme", value=True)

    st.markdown("### 📋 Sections | الأقسام")
    updated = []
    for i, sec in enumerate(st.session_state.exam_sections):
        with st.expander(f"Section {i+1} — {sec['name']} ({(SECTION_TYPES_AR if ar_only else SECTION_TYPES_EN).get(sec['type'],sec['type']).split('|')[0].strip()})", expanded=(i==0)):
            rc1,rc2,rc3,rc4,rc5 = st.columns([2,2,1,1,1])
            with rc1: sn  = st.text_input("Name (EN)",  sec["name"],               key=f"sn{i}")
            with rc2:
                tkeys  = list(SECTION_TYPES_EN.keys())
                cur    = tkeys.index(sec["type"]) if sec["type"] in tkeys else 0
                styp   = st.selectbox("Type", tkeys, index=cur, format_func=lambda x: (SECTION_TYPES_AR if ar_only else SECTION_TYPES_EN).get(x,x), key=f"st{i}")
            with rc3: smk = st.number_input("Marks",1,200,sec["marks"], key=f"sm{i}")
            with rc4: snq = st.number_input("Qs",  1,30, sec["num_q"],  key=f"sq{i}")
            with rc5:
                st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)
                if st.button("🗑️", key=f"del{i}"):
                    st.session_state.exam_sections.pop(i); st.rerun()
            sna = st.text_input("Name (AR)", sec.get("name_ar",""), key=f"sna{i}")
            sd  = st.text_input("Instructions (EN)", sec.get("desc",""),    key=f"sd{i}")
            sda = st.text_input("Instructions (AR)", sec.get("desc_ar",""), key=f"sda{i}")
            updated.append({"name":sn,"name_ar":sna,"type":styp,"marks":smk,"num_q":snq,"desc":sd,"desc_ar":sda})
    st.session_state.exam_sections = updated

    ac1, ac2 = st.columns(2)
    with ac1:
        if st.button("➕ " + ("إضافة قسم" if ar_only else "Add Section"), use_container_width=True):
            n2 = len(st.session_state.exam_sections)+1
            st.session_state.exam_sections.append({"name":f"Section {chr(64+n2)}","name_ar":f"القسم {n2}","type":"short_answer","marks":20,"num_q":4,"desc":"","desc_ar":""})
            st.rerun()
    with ac2:
        tot = sum(s["marks"] for s in st.session_state.exam_sections)
        st.markdown(f'<div style="background:#090e1a;border:1px solid #1a2a45;border-radius:8px;padding:.5rem .9rem;font-size:.82rem;color:#8899bb;text-align:center">Configured: <b style="color:#60a5fa">{tot}</b> / <b style="color:#fff">{total_mks}</b> marks</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("---")
    if ar_only:
        st.markdown("### 🎯 تعليمات مخصصة (اختياري)")
        exam_cp = st.text_area("", placeholder="مثال: ركز على المتوسط الحسابي وطريقة الوسط المفترض فقط. أضف أسئلة حسابية صعبة...", height=90, label_visibility="collapsed", key="exam_cp")
    else:
        st.markdown("### 🎯 Custom Instructions (optional)")
        exam_cp = st.text_area("", placeholder="Example: Focus on arithmetic mean and assumed mean method. Make Section B harder than Section A. Include a frequency table question...", height=90, label_visibility="collapsed", key="exam_cp")

    if st.button("📝 " + ("توليد الاختبار" if ar_only else "Generate Exam Paper"), type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        se = st.empty(); pe = st.empty()
        try:
            prog(se, pe, "🧠 AI generating exam…", 20)
            ci  = f"Course: {course_name}." if course_name else ""
            li  = f"Lecturer: {lecturer}." if lecturer else ""
            fi  = f"Focus on: {focus_topic}." if focus_topic else ""
            ecp = f"\n\nLECTURER INSTRUCTIONS (highest priority):\n{exam_cp.strip()}" if exam_cp and exam_cp.strip() else ""
            sec_spec = "\n".join(f'  "{s["name"]}": {s["num_q"]} {(SECTION_TYPES_AR if ar_only else SECTION_TYPES_EN).get(s["type"],"").split("|")[0].strip()} questions, {s["marks"]} marks. Instructions: {s["desc"] or "Standard."}' for s in st.session_state.exam_sections)
            total_qs = sum(s["num_q"] for s in st.session_state.exam_sections)

            def stmpl(sec):
                t=sec["type"]; mk=sec["marks"]; n=sec["num_q"]; qmk=max(1,round(mk/n))
                base=f'"name":"{sec["name"]}","name_ar":"{sec["name_ar"]}","type":"{t}","description":"{(SECTION_TYPES_AR if ar_only else SECTION_TYPES_EN).get(t,"").split("|")[0].strip()}","description_ar":"{(SECTION_TYPES_AR if ar_only else SECTION_TYPES_EN).get(t,"").split("|")[-1].strip()}","marks":{mk},"instructions":"{sec["desc"] or "Answer all questions."}","instructions_ar":"{sec["desc_ar"] or "أجب على جميع الأسئلة."}"'
                if t=="mcq":
                    return '{'+base+',"questions":[{"num":"1","text":"Question?","text_ar":"السؤال؟","marks":'+str(qmk)+',"answer_lines":1,"options":{"A":"option","B":"option","C":"option","D":"option"},"correct":"A","model_answer":"A — explanation","model_answer_ar":"أ — الشرح"}]}'
                elif t=="true_false":
                    return '{'+base+',"questions":[{"num":"1","text":"Statement.","text_ar":"العبارة.","marks":'+str(qmk)+',"answer_lines":1,"model_answer":"True/False — reason","model_answer_ar":"صح/خطأ — السبب"}]}'
                elif t=="fill_blank":
                    return '{'+base+',"questions":[{"num":"1","text":"Sentence with _______ blank.","text_ar":"جملة مع فراغ.","marks":'+str(qmk)+',"answer_lines":1,"model_answer":"correct word","model_answer_ar":"الكلمة الصحيحة"}]}'
                elif t=="short_answer":
                    return '{'+base+',"questions":[{"num":"1","text":"Short question.","text_ar":"السؤال.","marks":'+str(qmk)+',"answer_lines":4,"model_answer":"Key points for full marks","model_answer_ar":"النقاط الأساسية"}]}'
                elif t=="long_answer":
                    return '{'+base+',"questions":[{"num":"1","text":"Full question.","text_ar":"السؤال الكامل.","marks":'+str(qmk)+',"answer_lines":12,"parts":[{"part":"a","text":"Part a","text_ar":"الجزء أ","marks":'+str(round(qmk/3))+',"answer_lines":4,"model_answer":"model","model_answer_ar":"النموذج"},{"part":"b","text":"Part b","text_ar":"الجزء ب","marks":'+str(round(qmk/3))+',"answer_lines":4,"model_answer":"model","model_answer_ar":"النموذج"},{"part":"c","text":"Part c","text_ar":"الجزء ج","marks":'+str(qmk-2*round(qmk/3))+',"answer_lines":4,"model_answer":"model","model_answer_ar":"النموذج"}],"model_answer":"Full answer","model_answer_ar":"الإجابة الكاملة"}]}'
                elif t=="calculation":
                    return '{'+base+',"questions":[{"num":"1","text":"Numerical problem.","text_ar":"مسألة حسابية.","marks":'+str(qmk)+',"answer_lines":10,"parts":[{"part":"a","text":"Setup","text_ar":"الإعداد","marks":'+str(round(qmk/3))+',"answer_lines":4,"model_answer":"Step 1...","model_answer_ar":"الخطوة 1"},{"part":"b","text":"Solve","text_ar":"الحل","marks":'+str(round(qmk/3))+',"answer_lines":5,"model_answer":"Calculation","model_answer_ar":"الحساب"},{"part":"c","text":"Interpret","text_ar":"التفسير","marks":'+str(qmk-2*round(qmk/3))+',"answer_lines":2,"model_answer":"Interpretation","model_answer_ar":"التفسير"}],"model_answer":"Full solution","model_answer_ar":"الحل الكامل"}]}'
                elif t=="matching":
                    return '{'+base+',"col_a":["Term 1","Term 2","Term 3","Term 4","Term 5"],"col_b":["Definition A","Definition B","Definition C","Definition D","Definition E"],"questions":[{"num":"1","text":"Match Column A with Column B.","text_ar":"طابق العمود أ مع العمود ب.","marks":'+str(mk)+',"answer_lines":2,"model_answer":"1-B 2-D 3-A 4-C 5-E","model_answer_ar":"1-ب 2-د 3-أ 4-ج 5-هـ"}]}'
                else:
                    return '{'+base+',"questions":[{"num":"1","text":"Question.","text_ar":"السؤال.","marks":'+str(qmk)+',"answer_lines":8,"model_answer":"Model answer","model_answer_ar":"نموذج الإجابة"}]}'

            secs_json = "[" + ",\n".join(stmpl(s) for s in st.session_state.exam_sections) + "]"

            prompt = f"""You are a chief university examiner. Read this PDF and create a complete professional exam.
{ci} {li} Duration: {exam_dur}. Total marks: {total_mks}. Difficulty: {exam_diff2}. {fi}
{lang_instr()}

STRUCTURE (follow exactly):
{sec_spec}

CRITICAL RULES:{ecp}
- NEVER say "from the document", "according to the text", "as stated in", "the document" — write standalone academic questions.
- Write as an examiner testing knowledge directly.
- MCQ: one correct answer, three plausible distractors.
- Matching: provide col_a (5 real terms) and col_b (5 real definitions from the content).
- Calculation: use real numbers from the content.
- Complete model answers with all marking points.

Return raw JSON only, no fences:
{{"title":"Exam Title","title_ar":"عنوان الاختبار","institution":"{institution or 'University'}","institution_ar":"{institution or 'الجامعة'}","course":"{course_name or 'Course'}","course_ar":"{course_name or 'المادة'}","lecturer":"{lecturer or ''}","lecturer_ar":"{lecturer or ''}","duration":"{exam_dur}","total_marks":{total_mks},"date":"________________",
"instructions":[{{"en":"Read all questions carefully.","ar":"اقرأ جميع الأسئلة بعناية."}},{{"en":"Show all working for calculations.","ar":"اعرض جميع خطوات الحل."}},{{"en":"Mobile phones not permitted.","ar":"لا يُسمح بالهواتف المحمولة."}}],
"sections":{secs_json}}}
Replace ALL template questions with REAL questions from the PDF content. Generate exactly {total_qs} questions total."""
            raw  = call_gemini(api_key, prompt, st.session_state.pdf_b64, tokens=5000)
            prog(se, pe, "✅ Parsing exam…", 80)
            data = safe_parse(raw)
            st.session_state.exam_data = data
            se.empty(); pe.empty()
        except Exception as e:
            se.empty(); pe.empty(); st.error(str(e))

    if st.session_state.exam_data:
        data = st.session_state.exam_data
        docx = make_exam_docx(data, incl_ms, ar_only)
        st.success("✅ " + ("ورقة الاختبار جاهزة!" if ar_only else "Exam paper ready!"))
        safe = re.sub(r"[^a-zA-Z0-9_\- ]","",data.get("title","exam"))[:40].strip().replace(" ","_") or "kaabe_exam"
        st.download_button("⬇️ " + ("تنزيل الاختبار" if ar_only else "Download Exam (.docx)"), data=docx, file_name=f"{safe}.docx",
                           mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                           use_container_width=True)

        d = data
        st.markdown(f"""
        <div style="background:#090e1a;border:1px solid #1a2a45;border-radius:10px;padding:1.1rem 1.4rem;margin-top:.8rem">
          <div style="text-align:center;border-bottom:1px solid #1a2a45;padding-bottom:.7rem;margin-bottom:.7rem">
            <div style="font-size:.8rem;color:#60a5fa;font-weight:700">{d.get('institution','')}</div>
            <div style="font-size:1.1rem;font-weight:700;color:#fff;margin:.22rem 0">{d.get('title','')}</div>
            <div style="font-family:'Amiri',serif;font-size:1rem;color:#a78bfa;direction:rtl">{d.get('title_ar','')}</div>
            <div style="font-size:.76rem;color:#5a7099;margin-top:.22rem">{d.get('course','')} · {d.get('duration','')} · {d.get('total_marks','')} marks</div>
          </div>
        """, unsafe_allow_html=True)
        st.markdown("**Instructions:**")
        for inst in d.get("instructions",[]):
            en = inst.get("en","") if isinstance(inst,dict) else str(inst)
            ar = inst.get("ar","") if isinstance(inst,dict) else ""
            st.markdown(f"- {en}" + (f"  |  *{ar}*" if ar and show_ar else ""))
        st.markdown("---")
        for sec in d.get("sections",[]):
            stype = sec.get("type","short_answer")
            name_ar_s = f" | {sec.get('name_ar','')}" if sec.get("name_ar") and show_ar else ""
            st.markdown(f'<div class="exam-sec">{sec.get("name","")}{name_ar_s}  —  {sec.get("description","")}  ({sec.get("marks","")} marks)</div>', unsafe_allow_html=True)
            if stype=="matching" and sec.get("col_a"):
                mc1, mc2 = st.columns(2)
                with mc1:
                    st.markdown("**Column A**")
                    for i2,v in enumerate(sec["col_a"]): st.markdown(f"{i2+1}. {v}")
                with mc2:
                    st.markdown("**Column B**")
                    for i2,v in enumerate(sec.get("col_b",[])): st.markdown(f"{chr(65+i2)}. {v}")
            for q in sec.get("questions",[]):
                qar = q.get("text_ar","")
                st.markdown(f'<div class="exam-q"><span class="exam-qn">Q{q.get("num","")}.&nbsp;</span>{q.get("text","")}<span class="mktag">[{q.get("marks","")} marks]</span></div>', unsafe_allow_html=True)
                if qar and show_ar:
                    st.markdown(f'<div style="font-family:Amiri,serif;direction:rtl;text-align:right;font-size:.83rem;color:#7ab3d4;padding:.18rem 0">{qar}</div>', unsafe_allow_html=True)
                if stype=="mcq" and q.get("options"):
                    for k,v in q["options"].items():
                        st.markdown(f'<div style="padding:.15rem .5rem .15rem 1.4rem;font-size:.8rem;color:#8899bb">{k}) {v}</div>', unsafe_allow_html=True)
                elif q.get("parts"):
                    for pt in q.get("parts",[]):
                        pt_ar = pt.get("text_ar","")
                        st.markdown(f'<div class="exam-q" style="padding-left:1.6rem"><span class="exam-qn">({pt.get("part","")})&nbsp;</span>{pt.get("text","")}<span class="mktag">[{pt.get("marks","")} mk]</span></div>', unsafe_allow_html=True)
                        if pt_ar and show_ar:
                            st.markdown(f'<div style="font-family:Amiri,serif;direction:rtl;text-align:right;font-size:.8rem;color:#7ab3d4;padding-right:1.4rem">{pt_ar}</div>', unsafe_allow_html=True)
                        for _ in range(min(pt.get("answer_lines",3),4)):
                            st.markdown('<div class="ans-ln"></div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        if incl_ms:
            with st.expander("📋 " + ("مخطط التصحيح" if ar_only else "Mark Scheme")):
                for sec in d.get("sections",[]):
                    st.markdown(f"**{sec.get('name','')}**")
                    for q in sec.get("questions",[]):
                        st.markdown(f"**Q{q.get('num','')}** [{q.get('marks','')} mk]: {q.get('model_answer','')}")
                        if show_ar and q.get("model_answer_ar"): st.markdown(f"*{q['model_answer_ar']}*")
                        if q.get("correct"):
                            c2 = q["correct"]; opts2 = q.get("options",{})
                            st.markdown(f"  ✓ **{c2}**: {opts2.get(c2,'')}")
                        if q.get("parts"):
                            for pt in q["parts"]: st.markdown(f"  **({pt.get('part','')})** {pt.get('model_answer','')}")

# ══════════════════════════════════════════════════════════════
# 4 · SMART SUMMARY
# ══════════════════════════════════════════════════════════════
elif tool == "summary":
    st.markdown("## 📋 " + ("الملخص الذكي" if ar_only else "Smart Summary"))
    c1,c2 = st.columns(2)
    with c1:
        sum_depth = st.selectbox("Depth",["Quick overview","Standard","Detailed"])
        incl_kw   = st.checkbox("Key terms & definitions", value=True)
    with c2:
        incl_fo   = st.checkbox("Extract all formulas",    value=True)
        incl_mm   = st.checkbox("Mind map structure",      value=True)

    st.markdown("---")
    if ar_only:
        st.markdown("### 🎯 تعليمات مخصصة (اختياري)")
        sum_cp = st.text_area("", placeholder="مثال: ركز على المصطلحات الرياضية والصيغ الأساسية فقط...", height=90, label_visibility="collapsed", key="sum_cp")
    else:
        st.markdown("### 🎯 Custom Instructions (optional)")
        sum_cp = st.text_area("", placeholder="Example: Focus on key formulas and definitions only. Include all worked examples. Skip the introduction sections...", height=90, label_visibility="collapsed", key="sum_cp")

    if st.button("📋 " + ("توليد الملخص" if ar_only else "Generate Summary"), type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        se = st.empty(); pe = st.empty()
        try:
            prog(se, pe, "🧠 AI summarizing…", 35)
            fi = f"Focus on: {focus_topic}." if focus_topic else ""
            prompt = f"""Create a {sum_depth} academic summary of this PDF. {fi}
{lang_instr()}
NEVER say "from the document" — state all facts directly.{scp}
Return raw JSON only:
{{"title":"...","title_ar":"...","subject":"...","subject_ar":"...",
"overview":"2-3 sentence overview","overview_ar":"نظرة عامة",
"sections":[{{"heading":"...","heading_ar":"...","summary":"3-5 sentences","summary_ar":"...","key_points":["point 1","point 2","point 3"],"key_points_ar":["نقطة 1","نقطة 2","نقطة 3"]}}],
"key_terms":[{{"term":"...","term_ar":"...","definition":"...","definition_ar":"...","example":"..."}}],
"formulas":[{{"name":"...","name_ar":"...","formula":"...","meaning":"...","meaning_ar":"...","variables":"..."}}],
"mind_map":{{"center":"main topic","center_ar":"الموضوع","branches":[{{"topic":"branch","topic_ar":"فرع","subtopics":["s1","s2","s3"],"subtopics_ar":["ف1","ف2","ف3"]}}]}},
"key_conclusions":["c1","c2","c3","c4"],"key_conclusions_ar":["ن1","ن2","ن3","ن4"]}}"""
            raw  = call_gemini(api_key, prompt, st.session_state.pdf_b64, tokens=8000)
            prog(se, pe, "✅ Done!", 90)
            data = safe_parse(raw)
            st.session_state.sum_data = data
            se.empty(); pe.empty()
        except Exception as e:
            se.empty(); pe.empty(); st.error(str(e))

    if st.session_state.sum_data:
        data = st.session_state.sum_data
        docx = make_summary_docx(data, ar_only)
        st.download_button("⬇️ " + ("تنزيل الملخص" if ar_only else "Download Summary (.docx)"), data=docx, file_name="kaabe_summary.docx",
                           mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                           use_container_width=True)
        ov_ar = data.get("overview_ar","")
        st.markdown(f'<div class="card"><div class="ctitle">📌 Overview</div><div style="font-size:.88rem;color:#8899bb;line-height:1.8">{data.get("overview","")}</div>{"<div class=\"sum-ar\" style=\"margin-top:.5rem\">"+ov_ar+"</div>" if ov_ar and show_ar else ""}</div>', unsafe_allow_html=True)
        for sec in data.get("sections",[]):
            h_ar = sec.get("heading_ar",""); s_ar = sec.get("summary_ar","")
            st.markdown(f'<div class="sum-s"><div class="sum-h">{sec.get("heading","")}</div>{"<div class=\"sum-ar\">"+h_ar+"</div>" if h_ar and show_ar else ""}<div class="sum-txt">{sec.get("summary","")}</div>{"<div class=\"sum-txt\" style=\"direction:rtl;text-align:right;font-family:Amiri,serif;margin-top:.4rem\">"+s_ar+"</div>" if s_ar and show_ar else ""}</div>', unsafe_allow_html=True)
            kps = sec.get("key_points",[]); kps_ar = (sec.get("key_points_ar") or []) + [""]*20
            for kp, kp_ar in zip(kps, kps_ar):
                st.markdown(f'<div style="padding:.13rem .5rem .13rem .9rem;font-size:.82rem;color:#8ab4d4">▸ {kp}{" | "+kp_ar if kp_ar and show_ar else ""}</div>', unsafe_allow_html=True)
        c1_s, c2_s = st.columns(2)
        with c1_s:
            if incl_kw and data.get("key_terms"):
                st.markdown('<div class="card"><div class="ctitle">📚 Key Terms</div>', unsafe_allow_html=True)
                for kt in data["key_terms"]:
                    t_ar = kt.get("term_ar",""); d_ar = kt.get("definition_ar","")
                    st.markdown(f'<div style="margin-bottom:.65rem"><span class="kterm">{kt.get("term","")}</span>{"<span class=\"kterm\" style=\"font-family:Amiri,serif\">"+t_ar+"</span>" if t_ar and show_ar else ""}<div style="font-size:.78rem;color:#8899bb;margin-top:.22rem">{kt.get("definition","")}</div>{"<div style=\"font-size:.76rem;color:#5a7099;direction:rtl;text-align:right;font-family:Amiri,serif\">"+d_ar+"</div>" if d_ar and show_ar else ""}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
        with c2_s:
            if incl_fo and data.get("formulas"):
                st.markdown('<div class="card"><div class="ctitle">📐 Formulas</div>', unsafe_allow_html=True)
                for f in data["formulas"]:
                    n_ar = f.get("name_ar",""); m_ar = f.get("meaning_ar","")
                    st.markdown(f'<div style="margin-bottom:.75rem"><div style="font-family:monospace;font-size:.92rem;color:#60a5fa;background:#090e1a;padding:.32rem .65rem;border-radius:5px;margin-bottom:.22rem">{f.get("formula","")}</div><div style="font-size:.73rem;color:#5a7099">{f.get("name","")}{" | "+n_ar if n_ar and show_ar else ""} — {f.get("meaning","")}{" | "+m_ar if m_ar and show_ar else ""}</div></div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
        if incl_mm and data.get("mind_map"):
            mm = data["mind_map"]; c_ar = mm.get("center_ar","")
            st.markdown(f'<div class="card"><div class="ctitle">🗺️ Mind Map</div><div style="text-align:center;font-family:Syne,sans-serif;font-size:1.05rem;font-weight:700;color:#2563eb;padding:.6rem;background:#090e1a;border-radius:7px;margin-bottom:.7rem">{mm.get("center","")}{" | "+c_ar if c_ar and show_ar else ""}</div>', unsafe_allow_html=True)
            brc = st.columns(min(len(mm.get("branches",[])),4))
            for i2, br in enumerate(mm.get("branches",[])):
                with brc[i2 % len(brc)]:
                    t_ar = br.get("topic_ar","")
                    st.markdown(f'<div style="background:#090e1a;border:1px solid #1e3060;border-radius:7px;padding:.6rem;margin-bottom:.45rem"><div style="font-weight:600;color:#60a5fa;font-size:.8rem;margin-bottom:.32rem">{br.get("topic","")}{" | "+t_ar if t_ar and show_ar else ""}</div>', unsafe_allow_html=True)
                    subs = br.get("subtopics",[]); subs_ar = (br.get("subtopics_ar") or []) + [""]*20
                    for s2, s2_ar in zip(subs, subs_ar):
                        st.markdown(f'<div style="font-size:.73rem;color:#5a7099;padding:1px 0">· {s2}{" | "+s2_ar if s2_ar and show_ar else ""}</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><div class="ctitle">✅ Key Conclusions</div>', unsafe_allow_html=True)
        concs = data.get("key_conclusions",[]); concs_ar = (data.get("key_conclusions_ar") or []) + [""]*20
        for c3, c3_ar in zip(concs, concs_ar):
            st.markdown(f'<div style="padding:.2rem 0;font-size:.86rem;color:#8ab4d4">✓ &nbsp;{c3}{" | "+c3_ar if c3_ar and show_ar else ""}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# 5 · FLASHCARDS
# ══════════════════════════════════════════════════════════════
elif tool == "flashcards":
    st.markdown("## 🃏 " + ("البطاقات التعليمية" if ar_only else "Flashcard Study Set"))
    c1,c2 = st.columns(2)
    with c1: fc_type = st.selectbox("Type",  ["Definition","Concept","Formula & Application","Mixed"])
    with c2: fc_lvl  = st.selectbox("Level", ["Introductory","Intermediate","Advanced"])

    st.markdown("---")
    if ar_only:
        st.markdown("### 🎯 تعليمات مخصصة (اختياري)")
        fc_cp = st.text_area("", placeholder="مثال: ركز على بطاقات الصيغ الرياضية والتعريفات الأساسية فقط...", height=90, label_visibility="collapsed", key="fc_cp")
    else:
        st.markdown("### 🎯 Custom Instructions (optional)")
        fc_cp = st.text_area("", placeholder="Example: Focus on formula cards with worked examples. Include definition cards for all key terms. Skip trivial facts...", height=90, label_visibility="collapsed", key="fc_cp")

    if st.button("🃏 " + ("توليد البطاقات" if ar_only else "Generate Flashcards"), type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        se = st.empty(); pe = st.empty()
        try:
            prog(se, pe, "🧠 Creating flashcards…", 40)
            fi  = f"Focus on: {focus_topic}." if focus_topic else ""
            fcp = f"\n\nLECTURER INSTRUCTIONS (highest priority):\n{fc_cp.strip()}" if fc_cp and fc_cp.strip() else ""
            prompt = f"""Create {num_fc} study flashcards. Type: {fc_type}. Level: {fc_lvl}. {fi}
{lang_instr()}
NEVER say "from the document" — write standalone academic content.{fcp}
Return raw JSON only:
{{"subject":"...","subject_ar":"...","cards":[{{"num":1,"front":"Question or term","front_ar":"السؤال أو المصطلح","back":"Complete answer","back_ar":"الإجابة الكاملة","type":"{fc_type}","topic":"topic","topic_ar":"الموضوع","hint":"memory hint","hint_ar":"تلميح"}}]}}
Generate exactly {num_fc} cards covering all important topics."""
            raw  = call_gemini(api_key, prompt, st.session_state.pdf_b64, tokens=3000)
            prog(se, pe, "✅ Done!", 90)
            data = safe_parse(raw)
            st.session_state.fc_data = data
            st.session_state.fc_idx = 0
            st.session_state.fc_show = False
            se.empty(); pe.empty()
        except Exception as e:
            se.empty(); pe.empty(); st.error(str(e))

    if st.session_state.fc_data:
        data   = st.session_state.fc_data
        cards  = data.get("cards",[])
        idx    = st.session_state.fc_idx
        show   = st.session_state.fc_show
        if cards:
            card   = cards[idx % len(cards)]
            pct    = int((idx+1) / len(cards) * 100)
            top_ar = card.get("topic_ar","")
            st.markdown(f'<div class="pb"><div class="pf" style="width:{pct}%"></div></div>', unsafe_allow_html=True)
            st.markdown(f'<div style="text-align:center;font-size:.72rem;color:#5a7099;margin-bottom:.45rem">Card {idx+1}/{len(cards)} · {card.get("topic","")}{" | "+top_ar if top_ar and show_ar else ""} · <span style="color:#2563eb">{card.get("type","")}</span></div>', unsafe_allow_html=True)
            main_text = card.get("back","") if show else card.get("front","")
            main_ar   = card.get("back_ar","") if show else card.get("front_ar","")
            hint = card.get("hint",""); hint_ar = card.get("hint_ar","")
            st.markdown(
                f'<div class="fc">'
                f'<div class="fc-lbl">{"✅ ANSWER | الإجابة" if show else "❓ QUESTION | السؤال"}</div>'
                f'<div class="fc-txt">{main_text}</div>'
                f'{"<div class=\"fc-ar\">"+main_ar+"</div>" if main_ar and show_ar else ""}'
                f'{"<div style=\"font-size:.71rem;color:#5a7099;margin-top:.65rem\">💡 "+hint+(" | "+hint_ar if hint_ar and show_ar else "")+"</div>" if show and hint else ""}'
                f'</div>', unsafe_allow_html=True)
            bc1,bc2,bc3,bc4 = st.columns(4)
            with bc1:
                if st.button("⬅️ Prev", use_container_width=True):
                    st.session_state.fc_idx = max(0,idx-1); st.session_state.fc_show=False; st.rerun()
            with bc2:
                if st.button("🔄 Flip", use_container_width=True, type="primary"):
                    st.session_state.fc_show = not show; st.rerun()
            with bc3:
                if st.button("➡️ Next", use_container_width=True):
                    st.session_state.fc_idx = min(len(cards)-1,idx+1); st.session_state.fc_show=False; st.rerun()
            with bc4:
                if st.button("🔀 Shuffle", use_container_width=True):
                    random.shuffle(cards); st.session_state.fc_data["cards"]=cards
                    st.session_state.fc_idx=0; st.session_state.fc_show=False; st.rerun()
        txt = f"KAABE FLASHCARDS — {data.get('subject','')} | {data.get('subject_ar','')}\n{'='*55}\n\n"
        for c in cards:
            txt += f"Card {c.get('num','')} [{c.get('type','')}] — {c.get('topic','')}\n"
            txt += f"Q: {c.get('front','')}\nQ(AR): {c.get('front_ar','')}\n"
            txt += f"A: {c.get('back','')}\nA(AR): {c.get('back_ar','')}\n"
            if c.get("hint"): txt += f"💡 {c['hint']} | {c.get('hint_ar','')}\n"
            txt += "\n"
        st.download_button("⬇️ " + ("تنزيل البطاقات" if ar_only else "Download Flashcards (.txt)"), data=txt.encode(), file_name="kaabe_flashcards.txt", mime="text/plain")
        with st.expander("📋 " + ("عرض جميع البطاقات" if ar_only else "View All Cards")):
            for c in cards:
                with st.expander(f"Card {c.get('num','')} · {str(c.get('front',''))[:55]}"):
                    st.markdown(f"**Q:** {c.get('front','')}  |  {c.get('front_ar','')}"); st.markdown(f"**A:** {c.get('back','')}  |  {c.get('back_ar','')}")
                    if c.get("hint"): st.markdown(f"💡 *{c['hint']}* | *{c.get('hint_ar','')}*")

# ══════════════════════════════════════════════════════════════
# 6 · AI TUTOR CHAT
# ══════════════════════════════════════════════════════════════
elif tool == "qa":
    st.markdown("## 💬 " + ("المعلم الذكي" if ar_only else "AI Tutor"))
    if not st.session_state.pdf_b64:
        st.warning("📄 Upload a PDF to start chatting.")
    else:
        st.markdown('<div style="font-size:.77rem;color:#5a7099;margin-bottom:.55rem">Quick questions | أسئلة سريعة:</div>', unsafe_allow_html=True)
        qcols = st.columns(4)
        quick_qs = [
            ("Summarise main topics", "لخص الموضوعات"),
            ("List all key formulas",  "اذكر الصيغ"),
            ("All definitions",        "جميع التعريفات"),
            ("Key conclusions",        "الاستنتاجات"),
            ("Create study plan",      "خطة دراسة"),
            ("Explain hardest concept","أصعب مفهوم"),
            ("3 practice questions",   "3 أسئلة تدريبية"),
            ("Explain in Arabic",      "شرح بالعربية"),
        ]
        for i2,(qq_en,qq_ar) in enumerate(quick_qs):
            lbl = qq_ar if ar_only else qq_en
            with qcols[i2%4]:
                if st.button(lbl, key=f"qq{i2}", use_container_width=True):
                    if api_key:
                        q_txt = qq_ar if ar_only else qq_en
                        st.session_state.chat.append({"role":"user","content":q_txt})

        for msg in st.session_state.chat:
            if msg["role"]=="user":
                st.markdown(f'<div class="qmsg quser"><div class="qlbl">{"أنت" if ar_only else "You"}</div>{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="qmsg qai"><div class="qlbl">🎓 Kaabe AI Tutor</div>{msg["content"]}</div>', unsafe_allow_html=True)

        if st.session_state.chat and st.session_state.chat[-1]["role"]=="user" and api_key:
            with st.spinner("🎓 Thinking…"):
                try:
                    history = "\n".join([f"{'Student' if m['role']=='user' else 'Professor'}: {m['content']}" for m in st.session_state.chat[-6:]])
                    ar_instr = "Answer in Arabic only." if ar_only else ""
                    prompt2 = f"""You are an expert university professor and tutor.
Answer academically but clearly. Include formulas, examples, calculations where relevant.
NEVER say "from the document" — answer as a knowledgeable professor.
{ar_instr}
Conversation:\n{history}
Answer the latest question based on the uploaded content."""
                    response = call_gemini(api_key, prompt2, st.session_state.pdf_b64, tokens=1500, json_mode=False)
                    st.session_state.chat.append({"role":"assistant","content":response})
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        c1i, c2i = st.columns([5,1])
        with c1i:
            ph = "اسأل أي سؤال…" if ar_only else "Ask anything about your document…"
            user_input = st.text_input("", placeholder=ph, label_visibility="collapsed", key="ci")
        with c2i:
            send = st.button("📨", use_container_width=True, type="primary")
        if send and user_input.strip():
            if not api_key: st.warning("Enter API key.")
            else: st.session_state.chat.append({"role":"user","content":user_input.strip()}); st.rerun()
        if st.session_state.chat:
            if st.button("🗑️ " + ("مسح المحادثة" if ar_only else "Clear chat")):
                st.session_state.chat = []; st.rerun()
