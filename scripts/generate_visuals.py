"""Generate LOOSY showcase SVG diagrams and animated GIFs with Pillow.

Regenerate with: python -m pip install -r requirements-assets.txt
                 python scripts/generate_visuals.py
"""
from __future__ import annotations
import math, random
from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "assets"
NAVY, DEEP, BLUE, CYAN, GLASS, ICE, MUTED = "#101113", "#191A1D", "#81BFE8", "#FF7043", "#232529", "#F2F0E9", "#A2A4AA"

def svg_doc(title, desc, width, height, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{NAVY}"/><stop offset="1" stop-color="{DEEP}"/></linearGradient><linearGradient id="edge"><stop stop-color="{BLUE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient><radialGradient id="glow"><stop stop-color="{CYAN}" stop-opacity=".17"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient><filter id="soft"><feGaussianBlur stdDeviation="16"/></filter><marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0 0L10 4L0 8Z" fill="{CYAN}"/></marker></defs><rect width="100%" height="100%" rx="28" fill="url(#bg)"/><circle cx="82%" cy="4%" r="32%" fill="url(#glow)"/><g opacity=".18" stroke="{BLUE}" stroke-width="1">{''.join(f'<path d="M0 {y}H{width}"/>' for y in range(70,height,70))}{''.join(f'<path d="M{x} 0V{height}"/>' for x in range(80,width,80))}</g>{body}</svg>'''

def node(x,y,w,h,title,sub="",accent=BLUE):
    return f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{GLASS}" stroke="{accent}" stroke-opacity=".8" stroke-width="2"/><rect x="{x}" y="{y}" width="6" height="{h}" rx="3" fill="{accent}"/><text x="{x+20}" y="{y+31}" fill="{ICE}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="18" font-weight="700">{escape(title)}</text>{f'<text x="{x+20}" y="{y+57}" fill="{MUTED}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="13">{escape(sub)}</text>' if sub else ''}</g>'

def edge(x1,y1,x2,y2,label=""):
    mx=(x1+x2)/2; my=(y1+y2)/2-10
    return f'<g><path d="M{x1} {y1} C{mx} {y1},{mx} {y2},{x2} {y2}" fill="none" stroke="url(#edge)" stroke-width="3" marker-end="url(#arrow)"/>{f'<text x="{mx}" y="{my}" text-anchor="middle" fill="{MUTED}" font-family="Arial" font-size="12">{escape(label)}</text>' if label else ''}</g>'

def make_diagrams():
    d=A/'diagrams'; d.mkdir(parents=True,exist_ok=True)
    n=[]; e=[]
    n += [node(42,195,165,78,'User input','text / audio'),node(250,195,170,78,'Frontend','web UI'),node(465,195,170,78,'FastAPI','same-origin routes'),node(680,195,190,78,'Agent graph','classify / plan'),node(914,195,190,78,'Tool gateway','policy / approval',CYAN)]
    n += [node(490,360,190,72,'Local model','Ollama',CYAN),node(710,360,190,72,'Memory / RAG','SQL + Chroma'),node(914,360,190,72,'Tool services','browser / desktop / files')]
    e = [edge(207,234,250,234),edge(420,234,465,234),edge(635,234,680,234),edge(870,234,914,234),edge(720,273,650,360),edge(805,273,805,360),edge(1008,273,1008,360)]
    body='<text x="42" y="70" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">LOOSY SYSTEM ARCHITECTURE</text><text x="42" y="103" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="15">Verified component boundaries from the inspected source snapshot</text>'%(ICE,MUTED)+''.join(n)+''.join(e)
    (d/'system-architecture.svg').write_text(svg_doc('LOOSY system architecture','User interface to FastAPI, agent graph, model and memory paths, then guarded tool services.',1160,490,body),encoding='utf-8')
    # AI lifecycle: label conceptual stages clearly.
    n=[]; e=[]; labels=[('Request','verified API input'),('Classify','source classifier'),('Plan','planner path'),('Assess','policy checks'),('Execute','registered tool'),('Verify','where wired'),('Respond','response path')]
    xs=[35,195,355,515,675,835,995]
    for i,(t,s) in enumerate(labels): n.append(node(xs[i],205,135,78,t,s,CYAN if i in (3,4) else BLUE))
    for i in range(6):e.append(edge(xs[i]+135,244,xs[i+1],244))
    body='<text x="35" y="70" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">REQUEST TO RESULT</text><text x="35" y="105" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="15">Reasoning/verification labels describe responsibilities; not every stage is a distinct runtime node.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)+'<text x="515" y="330" fill="%s" font-family="Arial" font-size="13">Approval branch is conditional on tool risk and policy.</text>'%MUTED
    (d/'ai-agent-lifecycle.svg').write_text(svg_doc('LOOSY AI agent lifecycle','A request passes through classification, planning, policy assessment, execution and response; verification coverage varies.',1160,420,body),encoding='utf-8')
    # Voice pipeline
    n=[]; e=[]; labels=[('Audio input','capture/upload'),('VAD','energy / optional WebRTC'),('Wake gate','when enabled'),('STT','faster-whisper path'),('Agent','chat workflow'),('TTS','Piper / SAPI path'),('Playback','route dependent')]; xs=[35,195,355,515,675,835,995]
    for i,(t,s) in enumerate(labels):n.append(node(xs[i],195,135,82,t,s,CYAN if i in (2,3) else BLUE))
    for i in range(6):e.append(edge(xs[i]+135,236,xs[i+1],236))
    body='<text x="35" y="66" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">VOICE PROCESSING</text><text x="35" y="100" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="15">Optional stages and runtime-dependent devices are shown as conditional.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)+'<text x="35" y="335" fill="%s" font-family="Arial" font-size="14">The inspected web mic affordance is preview behavior; backend voice APIs are separate.</text>'%MUTED
    (d/'voice-pipeline.svg').write_text(svg_doc('LOOSY voice pipeline','Audio can pass through VAD, optional wake detection, speech recognition, assistant processing and local speech synthesis.',1160,410,body),encoding='utf-8')
    # Automation approval/execution
    n=[]; labels=[('Request','user goal'),('Registry','named capability'),('Policy','risk + scope'),('Approval','conditional'),('Execute','permitted action'),('Verify','tool result')]; xs=[55,245,435,625,815,1005]
    for i,(t,s) in enumerate(labels):n.append(node(xs[i],190,145,80,t,s,CYAN if i in (2,3) else BLUE))
    e=[edge(xs[i]+145,230,xs[i+1],230) for i in range(5)]
    body='<text x="55" y="68" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">CONTROLLED AUTOMATION</text><text x="55" y="105" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="15">Planning an action is separate from executing it.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)+'<text x="635" y="315" fill="%s" font-family="Arial" font-size="14">Approval is requested for actions that the policy classifies as consequential.</text>'%MUTED
    (d/'automation-lifecycle.svg').write_text(svg_doc('LOOSY automation lifecycle','A proposed capability passes policy and conditional approval before tool execution and result handling.',1190,390,body),encoding='utf-8')
    # Memory
    n=[node(55,190,175,80,'Conversation','session context'),node(290,190,175,80,'Memory service','retrieval / persistence'),node(545,100,190,80,'SQL records','structured state'),node(545,290,190,80,'ChromaDB','local hash vectors'),node(820,190,205,80,'Retrieved context','returned to agent'),node(1060,190,110,80,'Agent','request path')]
    e=[edge(230,230,290,230),edge(465,220,545,140),edge(465,240,545,330),edge(735,140,820,210),edge(735,330,820,250),edge(1025,230,1060,230)]
    body='<text x="55" y="62" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">MEMORY &amp; RETRIEVAL</text><text x="55" y="98" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="15">SQL memory and Chroma retrieval have distinct fallback behavior.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)
    (d/'memory-architecture.svg').write_text(svg_doc('LOOSY memory architecture','Conversation context reaches a memory service, which uses structured SQL and ChromaDB retrieval before returning context.',1200,420,body),encoding='utf-8')
    # Security boundary
    n=[node(45,190,170,82,'Local user','loopback boundary'),node(285,190,170,82,'FastAPI','auth gap documented',CYAN),node(525,190,185,82,'ToolGateway','policy / risk'),node(780,100,170,82,'Approval','action-bound'),node(780,285,170,82,'Tool policy','filesystem / browser'),node(1010,190,155,82,'Execution','local / provider')]
    e=[edge(215,230,285,230),edge(455,230,525,230),edge(710,210,780,140),edge(710,250,780,325),edge(950,140,1010,210),edge(950,325,1010,250)]
    body='<text x="45" y="62" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">SECURITY BOUNDARIES</text><text x="45" y="98" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="15">Source-backed controls do not imply a security audit or authenticated remote service.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)+'<text x="45" y="390" fill="%s" font-family="Arial" font-size="14">JWT signature verification bypass and default development identity are documented limitations.</text>'%MUTED
    (d/'security-boundaries.svg').write_text(svg_doc('LOOSY security boundaries','Local-only request boundary, documented auth gap, policy and approval controls, and tool execution.',1200,450,body),encoding='utf-8')
    # Browser illustration.
    n=[node(60,190,190,82,'Browser request','URL / intent'),node(330,190,190,82,'Browser policy','destination checks'),node(600,190,190,82,'Playwright','inspect / preview'),node(870,190,210,82,'Gateway','approval if needed')]
    e=[edge(250,230,330,230),edge(520,230,600,230),edge(790,230,870,230)]
    body='<text x="60" y="70" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">BROWSER AUTOMATION</text><text x="60" y="108" fill="%s" font-family="Arial" font-size="15">Preview and policy boundaries precede consequential browser actions.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)
    (d/'browser-automation.svg').write_text(svg_doc('LOOSY browser automation lifecycle','Browser requests pass URL policy and Playwright inspection before gateway-controlled actions.',1140,360,body),encoding='utf-8')

    # Frontend/backend and persistent entity overviews.
    n=[node(55,185,175,78,'Browser','same-origin UI'),node(300,185,175,78,'FastAPI','JSON / stream'),node(545,185,175,78,'Agent graph','model / tools'),node(790,100,175,78,'SQL store','sessions / tasks'),node(790,270,175,78,'Ollama','local model',CYAN)]
    e=[edge(230,224,300,224),edge(475,224,545,224),edge(720,205,790,140),edge(720,245,790,310)]
    body='<text x="55" y="65" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">FRONTEND TO BACKEND</text><text x="55" y="102" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="15">The application serves its browser UI and API from the FastAPI process.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)
    (d/'frontend-backend.svg').write_text(svg_doc('LOOSY frontend and backend','Browser UI calls FastAPI routes, which connect to the agent graph and persistent services.',1040,390,body),encoding='utf-8')
    n=[node(60,90,190,78,'Users','owner records'),node(350,90,190,78,'Sessions','conversation groups'),node(640,90,190,78,'Messages','stored turns'),node(350,255,190,78,'Tasks','execution state'),node(640,255,190,78,'Approvals','pending decisions'),node(930,175,190,78,'Audit logs','record metadata')]
    e=[edge(250,129,350,129),edge(540,129,640,129),edge(155,168,350,255),edge(540,294,640,294),edge(540,168,730,255),edge(830,129,930,195),edge(830,294,930,230)]
    body='<text x="60" y="45" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="29" font-weight="700">STRUCTURED APPLICATION DATA</text><text x="60" y="365" fill="%s" font-family="Arial" font-size="14">Simplified entity relationships from SQLAlchemy models; not an exhaustive schema.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)
    (d/'database-entities.svg').write_text(svg_doc('LOOSY database entities','Simplified relational data model for users, sessions, messages, tasks, approvals and audit records.',1190,400,body),encoding='utf-8')
    n=[node(60,185,180,78,'Plan step','tool + params'),node(325,185,180,78,'Registry','known capability'),node(590,185,180,78,'Gateway','risk + policy',CYAN),node(855,100,180,78,'Approval','if required',CYAN),node(855,270,180,78,'Execute','after checks')]
    e=[edge(240,224,325,224),edge(505,224,590,224),edge(770,205,855,140),edge(770,245,855,310),edge(945,178,945,270)]
    body='<text x="60" y="65" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="30" font-weight="700">TOOL EXECUTION BOUNDARY</text><text x="60" y="102" fill="%s" font-family="Inter,Segoe UI,Arial" font-size="15">A plan is a proposal. Registered tools execute only after applicable checks.</text>'%(ICE,MUTED)+''.join(n)+''.join(e)
    (d/'tool-execution.svg').write_text(svg_doc('LOOSY tool execution boundary','Named tool calls are validated by the registry and gateway, and may pause for approval before execution.',1100,370,body),encoding='utf-8')
def font(size,bold=False):
    p=Path('C:/Windows/Fonts/segoeuib.ttf' if bold else 'C:/Windows/Fonts/segoeui.ttf')
    try:return ImageFont.truetype(str(p),size)
    except OSError:return ImageFont.load_default()

def gradient(size):
    w,h=size; im=Image.new('RGB',size); pix=im.load()
    for y in range(h):
        t=y/max(1,h-1); col=(int(16+7*t),int(17+8*t),int(19+10*t))
        for x in range(w): pix[x,y]=col
    return im

def glow_circle(im,cx,cy,r,color,alpha=90):
    lay=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lay); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(*color,alpha)); lay=lay.filter(ImageFilter.GaussianBlur(max(2,r//2))); im.alpha_composite(lay)

def save_gif(name,frames,duration=75):
    path=A/'animations'/name; path.parent.mkdir(parents=True,exist_ok=True)
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=duration,loop=0,optimize=True,disposal=2)
    return path

def robot_frame(frame,total,size=(960,600),state=None):
    im=gradient(size).convert('RGBA'); w,h=size; d=ImageDraw.Draw(im,'RGBA'); cx,cy=w//2,295
    random.seed(21)
    for i in range(70):
        x=random.randrange(w); y=random.randrange(h); d.ellipse((x,y,x+2,y+2),fill=(180,194,205,random.randrange(18,65)))
    glow_circle(im,cx,cy,190,(255,112,67),28); d=ImageDraw.Draw(im,'RGBA')
    t=frame/max(1,total); bob=math.sin(t*2*math.pi)*3
    # restrained floor light and halo, with the companion as the dominant object
    d.ellipse((cx-240,cy+215,cx+240,cy+245),fill=(0,0,0,120)); d.ellipse((cx-210,cy+210,cx+210,cy+228),outline=(255,112,67,70),width=2)
    # antennae
    d.line((cx-72,cy-144,cx-78,cy-188),fill=(120,130,139,255),width=5); d.line((cx+72,cy-144,cx+78,cy-188),fill=(120,130,139,255),width=5)
    d.ellipse((cx-84,cy-196,cx-72,cy-184),fill=(255,112,67,255)); d.ellipse((cx+72,cy-196,cx+84,cy-184),fill=(255,112,67,255))
    # short legs and feet
    d.rounded_rectangle((cx-86,cy+145,cx-28,cy+204),radius=20,fill=(191,194,196,255)); d.rounded_rectangle((cx+28,cy+145,cx+86,cy+204),radius=20,fill=(191,194,196,255))
    d.rounded_rectangle((cx-112,cy+184,cx-16,cy+220),radius=17,fill=(223,224,220,255),outline=(160,164,167,255),width=2); d.rounded_rectangle((cx+16,cy+184,cx+112,cy+220),radius=17,fill=(223,224,220,255),outline=(160,164,167,255),width=2)
    # arms behind the shell
    d.rounded_rectangle((cx-174,cy+12,cx-112,cy+135),radius=30,fill=(199,202,202,255),outline=(145,151,155,255),width=3); d.rounded_rectangle((cx+112,cy+12,cx+174,cy+135),radius=30,fill=(199,202,202,255),outline=(145,151,155,255),width=3)
    d.ellipse((cx-181,cy+116,cx-105,cy+168),fill=(44,47,51,255)); d.ellipse((cx+105,cy+116,cx+181,cy+168),fill=(44,47,51,255))
    # torso with ivory shell and soft highlights
    d.rounded_rectangle((cx-128,cy-8+bob,cx+128,cy+172+bob),radius=65,fill=(225,226,220,255),outline=(160,165,167,255),width=3)
    d.rounded_rectangle((cx-80,cy+35+bob,cx+80,cy+112+bob),radius=32,fill=(238,238,231,255),outline=(204,207,204,255),width=2)
    d.arc((cx-96,cy+3+bob,cx+96,cy+102+bob),200,340,fill=(255,255,249,190),width=5)
    # neck and oversized friendly head
    d.rounded_rectangle((cx-58,cy-45+bob,cx+58,cy+9+bob),radius=20,fill=(48,51,55,255))
    d.rounded_rectangle((cx-177,cy-174+bob,cx+177,cy+27+bob),radius=86,fill=(229,230,224,255),outline=(166,171,174,255),width=4)
    d.arc((cx-160,cy-164+bob,cx+160,cy+8+bob),195,342,fill=(255,255,250,220),width=8)
    # dark visor and side audio modules
    d.rounded_rectangle((cx-150,cy-151+bob,cx+150,cy+4+bob),radius=64,fill=(17,20,24,255),outline=(72,79,86,255),width=3)
    for sx in (-1,1):
        ex=cx+sx*177; d.ellipse((ex-22,cy-96+bob,ex+22,cy-28+bob),fill=(43,47,52,255),outline=(130,140,146,255),width=3); d.ellipse((ex-12,cy-82+bob,ex+12,cy-42+bob),fill=(104,115,124,255))
    # state-dependent face, all four labels exist in source UI state mapping
    active=state or ['idle','listening','thinking','speaking'][min(3,int(t*4))]
    eye_y=cy-84+bob; eye_color=(255,194,157,255) if active!='thinking' else (255,166,112,255)
    glow_circle(im,cx-58,eye_y,31,(255,112,67),70); glow_circle(im,cx+58,eye_y,31,(255,112,67),70); d=ImageDraw.Draw(im,'RGBA')
    eye_h=26 if active!='thinking' else 18
    if active=='listening': eye_h=30
    for ex in (cx-58,cx+58): d.ellipse((ex-13,eye_y-eye_h,ex+13,eye_y+eye_h),fill=eye_color)
    if active=='thinking':
        d.arc((cx-8,cy-45+bob,cx+48,cy-9+bob),198,335,fill=(255,184,142,230),width=4)
        d.ellipse((cx+111,cy-198+bob,cx+121,cy-188+bob),fill=(129,191,232,230))
    elif active=='speaking':
        for i in range(5):
            bar_h=7+int(abs(math.sin(frame*.8+i))*15); x=cx-32+i*16
            d.rounded_rectangle((x,cy-31+bob-bar_h/2,x+7,cy-31+bob+bar_h/2),radius=3,fill=(255,112,67,235))
    else:
        d.arc((cx-18,cy-52+bob,cx+18,cy-31+bob),10,170,fill=(255,187,154,240),width=3)
    if active=='listening':
        d.arc((cx-204,cy-194+bob,cx+204,cy+222+bob),208,332,fill=(255,112,67,135),width=3)
        d.arc((cx-224,cy-208+bob,cx+224,cy+238+bob),210,330,fill=(129,191,232,90),width=2)
    return im.convert('RGB')

def make_robot_hero_svg():
    p=A/'hero'/'loosy-hero.svg'; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 620" role="img" aria-labelledby="t d"><title id="t">LOOSY embodied intelligence companion</title><desc id="d">An original illustration based on the supplied LOOSY robot reference: a friendly ivory companion with a dark faceplate, warm Ember eyes, side audio modules and small antennae.</desc><defs><radialGradient id="back"><stop stop-color="#30333A"/><stop offset="1" stop-color="#101113"/></radialGradient><linearGradient id="shell" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#FFFDF5"/><stop offset=".48" stop-color="#E5E5DF"/><stop offset="1" stop-color="#AEB3B5"/></linearGradient><linearGradient id="face" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#272B30"/><stop offset="1" stop-color="#090B0E"/></linearGradient><radialGradient id="eye"><stop stop-color="#FFF1DF"/><stop offset=".42" stop-color="#FFB386"/><stop offset="1" stop-color="#FF7043"/></radialGradient><filter id="shadow"><feGaussianBlur stdDeviation="22"/></filter><filter id="eyeglow"><feGaussianBlur stdDeviation="12"/></filter><style>.idle{animation:breathe 4s ease-in-out infinite}.eye{animation:glow 3s ease-in-out infinite}@keyframes breathe{50%{transform:translateY(-4px)}}@keyframes glow{50%{opacity:.74}}@media(prefers-reduced-motion:reduce){.idle,.eye{animation:none}}</style></defs><rect width="960" height="620" rx="32" fill="url(#back)"/><ellipse cx="480" cy="548" rx="220" ry="24" fill="#000" opacity=".6" filter="url(#shadow)"/><ellipse cx="480" cy="538" rx="180" ry="11" fill="none" stroke="#FF7043" opacity=".28"/><g class="idle" stroke-linejoin="round"><path d="M408 126 397 64m155 62 11-62" stroke="#9EA4A8" stroke-width="8" stroke-linecap="round"/><circle cx="394" cy="53" r="8" fill="#FF7043"/><circle cx="566" cy="53" r="8" fill="#FF7043"/><rect x="405" y="413" width="66" height="92" rx="28" fill="url(#shell)" stroke="#AAB0B3" stroke-width="4"/><rect x="489" y="413" width="66" height="92" rx="28" fill="url(#shell)" stroke="#AAB0B3" stroke-width="4"/><path d="M390 486q-16 7-17 25v20q0 13 15 13h93v-29q0-18-18-25zM570 486q16 7 17 25v20q0 13-15 13h-93v-29q0-18 18-25z" fill="#D5D7D3" stroke="#91989C" stroke-width="4"/><rect x="336" y="302" width="72" height="151" rx="34" fill="url(#shell)" stroke="#AAB0B3" stroke-width="4" transform="rotate(7 372 377)"/><rect x="552" y="302" width="72" height="151" rx="34" fill="url(#shell)" stroke="#AAB0B3" stroke-width="4" transform="rotate(-7 588 377)"/><ellipse cx="371" cy="445" rx="37" ry="26" fill="#292D32"/><ellipse cx="589" cy="445" rx="37" ry="26" fill="#292D32"/><rect x="366" y="303" width="228" height="183" rx="72" fill="url(#shell)" stroke="#9EA5A8" stroke-width="4"/><path d="M403 352q77-31 154 0v63q-77 33-154 0z" fill="#F5F4EE" stroke="#C5C8C5" stroke-width="3"/><path d="M397 328q85 20 166 0" fill="none" stroke="#FFF" stroke-opacity=".65" stroke-width="8"/><rect x="440" y="270" width="80" height="58" rx="22" fill="#3B3F44"/><rect x="300" y="112" width="360" height="220" rx="96" fill="url(#shell)" stroke="#A6ACAF" stroke-width="5"/><path d="M330 168q18-52 76-62" fill="none" stroke="#FFF" stroke-opacity=".8" stroke-width="12" stroke-linecap="round"/><rect x="325" y="134" width="310" height="174" rx="70" fill="url(#face)" stroke="#596168" stroke-width="4"/><g class="eye"><ellipse cx="426" cy="214" rx="24" ry="35" fill="#FF7043" opacity=".46" filter="url(#eyeglow)"/><ellipse cx="534" cy="214" rx="24" ry="35" fill="#FF7043" opacity=".46" filter="url(#eyeglow)"/><ellipse cx="426" cy="214" rx="17" ry="26" fill="url(#eye)"/><ellipse cx="534" cy="214" rx="17" ry="26" fill="url(#eye)"/></g><path d="M465 261q15 13 30 0" fill="none" stroke="#FFC5A4" stroke-width="4" stroke-linecap="round"/><ellipse cx="291" cy="222" rx="38" ry="61" fill="#262A2F" stroke="#9AA1A5" stroke-width="5"/><ellipse cx="291" cy="222" rx="20" ry="39" fill="#68717A"/><ellipse cx="669" cy="222" rx="38" ry="61" fill="#262A2F" stroke="#9AA1A5" stroke-width="5"/><ellipse cx="669" cy="222" rx="20" ry="39" fill="#68717A"/></g><g fill="#FF7043"><circle cx="110" cy="122" r="2" opacity=".7"/><circle cx="840" cy="187" r="2" opacity=".7"/><circle cx="754" cy="84" r="1.5" opacity=".6"/></g></svg>''',encoding='utf-8')
def make_gifs():
    make_robot_hero_svg()
    states=[]
    state_names=['idle','listening','thinking','speaking']
    for name in state_names:
        for i in range(8):
            frame=robot_frame(i,8,state=name)
            draw=ImageDraw.Draw(frame,'RGBA')
            draw.text((34,25),f'LOOSY  /  SYSTEM STATE  /  {name.upper()}',font=font(17,True),fill=(255,154,115,245))
            draw.line((34,55,270,55),fill=(255,112,67,150),width=2)
            states.append(frame)
    save_gif('robot-states.gif',states,90)
    # Agent execution: sequential node illumination and moving packet.
    frames=[]; W,H=960,320; names=['REQUEST','CLASSIFY','PLAN','APPROVAL?','EXECUTE','VERIFY','REPLY']; xs=[30+i*132 for i in range(7)]
    for f in range(28):
        im=gradient((W,H)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA'); d.text((32,35),'LOOSY INTELLIGENCE LIFECYCLE',font=font(23,True),fill=(242,240,233,255))
        step=(f//4)%len(xs); progress=(f%4)/4
        for i,x in enumerate(xs):
            color=(255,112,67,255) if i==step else (129,191,232,160)
            d.rounded_rectangle((x,130,x+115,205),radius=14,fill=(35,37,41,255),outline=color,width=3 if i==step else 2)
            d.text((x+10,158),names[i],font=font(13,True),fill=(242,240,233,255))
            if i<len(xs)-1:d.line((x+115,168,x+132,168),fill=(255,112,67,180),width=3)
        x=xs[step]+20+int(progress*74); d.ellipse((x,112,x+12,124),fill=(255,112,67,255)); d.text((32,255),'Approval is conditional. Verification coverage varies by tool.',font=font(15),fill=(162,164,170,255))
        frames.append(im.convert('RGB'))
    save_gif('agent-thinking.gif',frames,85)
    # Voice waveform.
    frames=[]; W,H=960,300
    for f in range(24):
        im=gradient((W,H)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA'); d.text((34,30),'VOICE INTELLIGENCE',font=font(24,True),fill=(242,240,233,255))
        d.rounded_rectangle((30,78,W-30,236),radius=24,fill=(16,27,43,220),outline=(129,191,232,70),width=2)
        mid=157; pts=[]
        for x in range(46,W-45,4):
            t=x/W*math.pi*8+f*math.pi/12; y=mid+math.sin(t)*45*math.sin(t*.19+f*.08)+math.sin(t*2.4)*12
            pts.append((x,y))
        d.line(pts,fill=(255,112,67,230),width=3)
        for x,y in pts[::12]:d.ellipse((x-3,y-3,x+3,y+3),fill=(129,191,232,190))
        d.text((45,250),'AUDIO  →  VAD / WAKE  →  STT  →  AGENT  →  TTS',font=font(15,True),fill=(162,164,170,255)); frames.append(im.convert('RGB'))
    save_gif('voice-waveform.gif',frames,85)
    # Data packets along a verified high-level flow.
    frames=[]; W,H=960,420; boxes=[(45,165,'UI'),(245,165,'API'),(445,165,'AGENT'),(645,165,'GATEWAY'),(805,70,'TOOLS'),(805,275,'MEMORY')]
    paths=[((195,190),(245,190)),((395,190),(445,190)),((595,190),(645,190)),((775,177),(805,105)),((775,210),(805,305))]
    for f in range(28):
        im=gradient((W,H)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA'); d.text((36,35),'CONTROLLED DATA FLOW',font=font(24,True),fill=(242,240,233,255))
        for (x,y,t) in boxes:
            d.rounded_rectangle((x,y,x+145,y+68),radius=14,fill=(35,37,41,255),outline=(129,191,232,180),width=2); d.text((x+16,y+24),t,font=font(16,True),fill=(242,240,233,255))
        for idx,(a,b) in enumerate(paths):
            d.line((a,b),fill=(255,112,67,150),width=3); t=((f/28+idx*.17)%1); px=a[0]+(b[0]-a[0])*t; py=a[1]+(b[1]-a[1])*t; d.ellipse((px-6,py-6,px+6,py+6),fill=(255,112,67,255))
        d.text((36,368),'Approval gates consequential tool actions; this is not an unrestricted execution path.',font=font(14),fill=(162,164,170,255)); frames.append(im.convert('RGB'))
    save_gif('data-flow.gif',frames,85)

def make_logos_icons():
    logo=A/'logo'; icons=A/'icons'; logo.mkdir(exist_ok=True); icons.mkdir(exist_ok=True)
    (logo/'loosy-symbol.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img" aria-label="LOOSY companion face"><rect x="11" y="18" width="106" height="92" rx="38" fill="#E5E5DF" stroke="#AEB3B5" stroke-width="4"/><rect x="20" y="29" width="88" height="69" rx="28" fill="#101113" stroke="#596168" stroke-width="3"/><ellipse cx="45" cy="59" rx="7" ry="11" fill="#FFB386"/><ellipse cx="83" cy="59" rx="7" ry="11" fill="#FFB386"/><path d="M57 78q7 6 14 0" fill="none" stroke="#FFC5A4" stroke-width="3" stroke-linecap="round"/><circle cx="39" cy="13" r="3" fill="#FF7043"/><circle cx="89" cy="13" r="3" fill="#FF7043"/><path d="M40 18 39 8m49 10 1-10" stroke="#AEB3B5" stroke-width="3"/></svg>''',encoding='utf-8')
    (logo/'loosy-logo.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 140" role="img" aria-labelledby="t d"><title id="t">LOOSY - Embodied Intelligence</title><desc id="d">LOOSY companion mark and product identity.</desc><rect x="9" y="15" width="95" height="95" rx="36" fill="#E5E5DF" stroke="#AEB3B5" stroke-width="4"/><rect x="18" y="26" width="77" height="72" rx="26" fill="#101113" stroke="#596168" stroke-width="3"/><ellipse cx="42" cy="54" rx="6" ry="9" fill="#FFB386"/><ellipse cx="71" cy="54" rx="6" ry="9" fill="#FFB386"/><path d="M51 72q6 5 12 0" fill="none" stroke="#FFC5A4" stroke-width="3"/><text x="130" y="67" fill="#F2F0E9" font-family="Inter,Segoe UI,Arial" font-size="54" font-weight="750" letter-spacing="5">LOOSY</text><text x="132" y="101" fill="#FF9A73" font-family="Inter,Segoe UI,Arial" font-size="17" letter-spacing="2">EMBODIED INTELLIGENCE</text></svg>''',encoding='utf-8')
    paths={'ai-brain.svg':'<path d="M50 18a14 14 0 0 0-26 7 14 14 0 0 0-7 25 14 14 0 0 0 10 24V40a14 14 0 0 1 23-22Zm4 0a14 14 0 0 1 26 7 14 14 0 0 1 7 25 14 14 0 0 1-10 24V40a14 14 0 0 0-23-22Z"/>','voice.svg':'<path d="M50 66a14 14 0 0 0 14-14V28a14 14 0 0 0-28 0v24a14 14 0 0 0 14 14Zm-24-15a4 4 0 0 0-8 0 32 32 0 0 0 28 32v13H34a4 4 0 0 0 0 8h32a4 4 0 0 0 0-8H54V83a32 32 0 0 0 28-32 4 4 0 0 0-8 0 24 24 0 0 1-48 0Z"/>','memory.svg':'<path d="M20 24h60v52H20zm-8 10v52a8 8 0 0 0 8 8h60v-8H20V34zm20 2h36v6H32zm0 14h36v6H32zm0 14h24v6H32z"/>','automation.svg':'<path d="M50 12 60 22l-6 10 6 10 12 1 4 14-10 7-2 12-8 9H44l-8-9-2-12-10-7 4-14 12-1 6-10-6-10zm0 24a16 16 0 1 0 0 32 16 16 0 0 0 0-32Z"/>','security.svg':'<path d="M50 10 84 22v26c0 22-14 38-34 48C30 86 16 70 16 48V22Zm0 12L26 30v18c0 16 9 28 24 36 15-8 24-20 24-36V30Zm-5 39-10-10 6-6 7 7 15-16 6 6Z"/>'}
    for name,p in paths.items(): (icons/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{name[:-4].replace("-"," ")}" fill="none" stroke="#FF7043" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><g fill="#81BFE8" stroke="none">{p}</g></svg>',encoding='utf-8')

if __name__=='__main__':
    make_logos_icons(); make_diagrams(); make_gifs()
    for p in sorted((A/'hero').glob('*.gif'))+sorted((A/'animations').glob('*.gif')):
        print(f'{p.relative_to(ROOT)}: {p.stat().st_size:,} bytes')
