"""
🤖 AI Smart Email Assistant — Futuristic Neon Dashboard
Premium UI with glassmorphism, neon glows, animations, and interactive charts.
"""
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime
import sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from email_data import SAMPLE_EMAILS
from ai_engine import analyze_all_emails, analyze_email

st.set_page_config(page_title="AI Smart Email Assistant", page_icon="🤖", layout="wide", initial_sidebar_state="expanded")

# ═══════════════════════ FUTURISTIC CSS ═══════════════════════
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
.stApp {background:linear-gradient(160deg,#020617 0%,#0a0e27 30%,#0f172a 60%,#020617 100%);font-family:'Inter',sans-serif;}
#MainMenu,footer,header{visibility:hidden;}
[data-testid="stSidebar"]{background:linear-gradient(180deg,rgba(2,6,23,0.98),rgba(15,23,42,0.95));border-right:1px solid rgba(0,240,255,0.08);backdrop-filter:blur(20px);}

/* Neon Glow Keyframes */
@keyframes neonPulse{0%,100%{box-shadow:0 0 5px rgba(0,240,255,0.3),0 0 20px rgba(0,240,255,0.1),inset 0 0 15px rgba(0,240,255,0.05);}50%{box-shadow:0 0 10px rgba(0,240,255,0.5),0 0 40px rgba(0,240,255,0.15),inset 0 0 25px rgba(0,240,255,0.08);}}
@keyframes glowText{0%,100%{text-shadow:0 0 10px rgba(0,240,255,0.5),0 0 30px rgba(0,240,255,0.2);}50%{text-shadow:0 0 20px rgba(0,240,255,0.8),0 0 50px rgba(0,240,255,0.3);}}
@keyframes float{0%,100%{transform:translateY(0);}50%{transform:translateY(-6px);}}
@keyframes slideIn{from{opacity:0;transform:translateY(20px);}to{opacity:1;transform:translateY(0);}}
@keyframes borderGlow{0%,100%{border-color:rgba(0,240,255,0.2);}50%{border-color:rgba(0,240,255,0.5);}}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1);}50%{opacity:0.5;transform:scale(0.95);}}
@keyframes scanline{0%{top:-100%;}100%{top:200%;}}

/* Metric Cards - Neon Glass */
.neon-card{background:linear-gradient(135deg,rgba(0,240,255,0.03),rgba(139,92,246,0.03),rgba(0,0,0,0.4));border:1px solid rgba(0,240,255,0.15);border-radius:20px;padding:28px 20px;text-align:center;backdrop-filter:blur(20px);animation:neonPulse 3s ease-in-out infinite,slideIn 0.6s ease-out;position:relative;overflow:hidden;transition:all 0.4s cubic-bezier(0.4,0,0.2,1);}
.neon-card:hover{border-color:rgba(0,240,255,0.6);transform:translateY(-4px) scale(1.02);box-shadow:0 0 30px rgba(0,240,255,0.2),0 20px 40px rgba(0,0,0,0.4);}
.neon-card::before{content:'';position:absolute;top:-100%;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,rgba(0,240,255,0.6),transparent);animation:scanline 3s linear infinite;}
.neon-card .icon{font-size:2.5rem;margin-bottom:8px;animation:float 3s ease-in-out infinite;filter:drop-shadow(0 0 10px rgba(0,240,255,0.5));}
.neon-card .value{font-size:2.8rem;font-weight:800;font-family:'Orbitron',monospace;background:linear-gradient(135deg,#00f0ff,#8b5cf6,#00f0ff);background-size:200%;-webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:glowText 2s ease-in-out infinite;margin:4px 0;}
.neon-card .label{color:rgba(148,163,184,0.8);font-size:0.78rem;font-weight:600;text-transform:uppercase;letter-spacing:2px;font-family:'JetBrains Mono',monospace;}

/* Header Banner */
.hero-banner{background:linear-gradient(135deg,rgba(0,240,255,0.05),rgba(139,92,246,0.05),rgba(236,72,153,0.03));border:1px solid rgba(0,240,255,0.1);border-radius:24px;padding:40px;text-align:center;position:relative;overflow:hidden;animation:slideIn 0.8s ease-out;margin-bottom:32px;}
.hero-banner::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 30% 50%,rgba(0,240,255,0.08),transparent 60%),radial-gradient(ellipse at 70% 50%,rgba(139,92,246,0.06),transparent 60%);pointer-events:none;}
.hero-title{font-size:2.6rem;font-weight:800;font-family:'Orbitron',monospace;background:linear-gradient(135deg,#00f0ff,#8b5cf6,#ec4899,#00f0ff);background-size:300%;-webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:glowText 3s ease-in-out infinite;margin-bottom:8px;letter-spacing:2px;}
.hero-sub{color:rgba(148,163,184,0.7);font-size:1rem;font-weight:400;letter-spacing:1px;}
.hero-badge{display:inline-block;margin-top:16px;padding:6px 20px;border-radius:20px;background:rgba(0,240,255,0.1);border:1px solid rgba(0,240,255,0.3);color:#00f0ff;font-size:0.75rem;font-weight:600;letter-spacing:2px;font-family:'JetBrains Mono',monospace;}

/* Email Cards */
.email-card{background:linear-gradient(135deg,rgba(2,6,23,0.9),rgba(15,23,42,0.7));border:1px solid rgba(100,116,139,0.15);border-radius:16px;padding:18px 22px;margin:10px 0;transition:all 0.4s cubic-bezier(0.4,0,0.2,1);position:relative;overflow:hidden;animation:slideIn 0.5s ease-out;}
.email-card:hover{border-color:rgba(0,240,255,0.4);transform:translateX(6px);box-shadow:0 0 20px rgba(0,240,255,0.08),0 8px 30px rgba(0,0,0,0.3);}
.email-card.urgent{border-left:3px solid #ff0055;}.email-card.urgent:hover{box-shadow:0 0 20px rgba(255,0,85,0.15);}
.email-card.meeting{border-left:3px solid #00f0ff;}.email-card.meeting:hover{box-shadow:0 0 20px rgba(0,240,255,0.15);}
.email-card.task{border-left:3px solid #00ff88;}.email-card.task:hover{box-shadow:0 0 20px rgba(0,255,136,0.15);}
.email-card.general{border-left:3px solid #8b5cf6;}.email-card.general:hover{box-shadow:0 0 20px rgba(139,92,246,0.15);}
.email-from{color:#00f0ff;font-size:0.83rem;font-weight:600;font-family:'JetBrains Mono',monospace;}
.email-subject{color:#f1f5f9;font-size:1rem;font-weight:600;margin:6px 0 4px;}
.email-preview{color:rgba(148,163,184,0.6);font-size:0.8rem;line-height:1.5;}
.email-meta{display:flex;justify-content:space-between;align-items:center;margin-top:10px;}

/* Badges */
.badge{display:inline-block;padding:3px 12px;border-radius:20px;font-size:0.7rem;font-weight:700;letter-spacing:0.5px;font-family:'JetBrains Mono',monospace;text-shadow:0 0 10px currentColor;}
.badge-urgent{background:rgba(255,0,85,0.1);color:#ff0055;border:1px solid rgba(255,0,85,0.3);}
.badge-meeting{background:rgba(0,240,255,0.1);color:#00f0ff;border:1px solid rgba(0,240,255,0.3);}
.badge-task{background:rgba(0,255,136,0.1);color:#00ff88;border:1px solid rgba(0,255,136,0.3);}
.badge-general{background:rgba(139,92,246,0.1);color:#8b5cf6;border:1px solid rgba(139,92,246,0.3);}
.badge-priority-critical{background:rgba(255,0,85,0.1);color:#ff0055;border:1px solid rgba(255,0,85,0.3);}
.badge-priority-high{background:rgba(255,170,0,0.1);color:#ffaa00;border:1px solid rgba(255,170,0,0.3);}
.badge-priority-medium{background:rgba(0,255,136,0.1);color:#00ff88;border:1px solid rgba(0,255,136,0.3);}
.badge-priority-low{background:rgba(100,116,139,0.1);color:#64748b;border:1px solid rgba(100,116,139,0.3);}

/* Analysis Panel */
.glass-panel{background:linear-gradient(135deg,rgba(0,240,255,0.02),rgba(139,92,246,0.02),rgba(0,0,0,0.5));border:1px solid rgba(0,240,255,0.1);border-radius:20px;padding:24px;margin:14px 0;backdrop-filter:blur(20px);animation:slideIn 0.6s ease-out;position:relative;overflow:hidden;transition:all 0.3s ease;}
.glass-panel:hover{border-color:rgba(0,240,255,0.25);box-shadow:0 0 20px rgba(0,240,255,0.05);}
.panel-title{color:#00f0ff;font-size:0.8rem;font-weight:700;text-transform:uppercase;letter-spacing:2px;font-family:'JetBrains Mono',monospace;margin-bottom:12px;}
.panel-text{color:rgba(203,213,225,0.9);font-size:0.88rem;line-height:1.8;}

/* Reply Cards */
.reply-card{background:linear-gradient(135deg,rgba(0,255,136,0.03),rgba(0,240,255,0.02),rgba(0,0,0,0.3));border:1px solid rgba(0,255,136,0.15);border-radius:16px;padding:20px;margin:10px 0;transition:all 0.4s ease;animation:slideIn 0.5s ease-out;}
.reply-card:hover{border-color:rgba(0,255,136,0.5);box-shadow:0 0 25px rgba(0,255,136,0.08);transform:translateY(-2px);}
.reply-tone{color:#00ff88;font-size:0.75rem;font-weight:700;text-transform:uppercase;letter-spacing:2px;font-family:'JetBrains Mono',monospace;margin-bottom:10px;text-shadow:0 0 10px rgba(0,255,136,0.5);}
.reply-text{color:rgba(226,232,240,0.9);font-size:0.85rem;line-height:1.7;white-space:pre-line;}

/* Unread Indicator */
.unread-dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#00f0ff;animation:pulse 1.5s infinite;margin-right:8px;box-shadow:0 0 10px rgba(0,240,255,0.6);}

/* Sidebar styling */
.sidebar-logo{text-align:center;padding:24px 0;}
.sidebar-brand{font-size:1.4rem;font-weight:800;font-family:'Orbitron',monospace;background:linear-gradient(135deg,#00f0ff,#8b5cf6);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-top:10px;}
.sidebar-tag{color:rgba(100,116,139,0.7);font-size:0.7rem;font-family:'JetBrains Mono',monospace;letter-spacing:2px;margin-top:4px;}

/* Tabs */
.stTabs [data-baseweb="tab-list"]{gap:4px;background:rgba(2,6,23,0.6);border-radius:14px;padding:4px;border:1px solid rgba(0,240,255,0.08);}
.stTabs [data-baseweb="tab"]{border-radius:10px;color:#64748b;font-weight:500;}
.stTabs [aria-selected="true"]{background:linear-gradient(135deg,rgba(0,240,255,0.15),rgba(139,92,246,0.15))!important;color:#f1f5f9!important;box-shadow:0 0 15px rgba(0,240,255,0.1);}

/* Inputs */
.stTextInput>div>div>input,.stTextArea>div>div>textarea{background:rgba(2,6,23,0.8)!important;border:1px solid rgba(0,240,255,0.15)!important;color:#e2e8f0!important;border-radius:12px!important;font-family:'Inter',sans-serif!important;}
.stTextInput>div>div>input:focus,.stTextArea>div>div>textarea:focus{border-color:rgba(0,240,255,0.5)!important;box-shadow:0 0 15px rgba(0,240,255,0.1)!important;}
.stSelectbox>div>div{background:rgba(2,6,23,0.8)!important;border:1px solid rgba(0,240,255,0.15)!important;border-radius:12px!important;}
h1,h2,h3{color:#f1f5f9!important;font-weight:700!important;}
hr{border-color:rgba(0,240,255,0.08)!important;}
::-webkit-scrollbar{width:5px;}::-webkit-scrollbar-track{background:#020617;}::-webkit-scrollbar-thumb{background:rgba(0,240,255,0.3);border-radius:3px;}
</style>""", unsafe_allow_html=True)

# ═══════════════════════ INIT ═══════════════════════
@st.cache_data
def load_and_analyze_emails():
    return analyze_all_emails(SAMPLE_EMAILS)

if "analyzed_emails" not in st.session_state:
    st.session_state.analyzed_emails = load_and_analyze_emails()
if "selected_email_id" not in st.session_state:
    st.session_state.selected_email_id = None

analyzed_emails = st.session_state.analyzed_emails

# ═══════════════════════ HELPERS ═══════════════════════
def get_cat_class(c):
    if "Urgent" in c: return "urgent"
    if "Meeting" in c: return "meeting"
    if "Task" in c: return "task"
    return "general"

def get_badge(c): return f"badge-{get_cat_class(c)}"
def get_pri_badge(l):
    if "Critical" in l: return "badge-priority-critical"
    if "High" in l: return "badge-priority-high"
    if "Medium" in l: return "badge-priority-medium"
    return "badge-priority-low"

def fmt_date(d):
    try: return datetime.strptime(d,"%Y-%m-%d %H:%M:%S").strftime("%b %d, %I:%M %p")
    except: return d

def cat_stats(emails):
    s = {"🔴 Urgent":0,"📅 Meeting Request":0,"✅ Task Assignment":0,"💬 General Info":0}
    for e in emails:
        c = e["analysis"]["classification"]["category"]
        if c in s: s[c] += 1
    return s

# ═══════════════════════ SIDEBAR ═══════════════════════
with st.sidebar:
    st.markdown("""<div class="sidebar-logo">
        <div style="font-size:3.5rem;filter:drop-shadow(0 0 20px rgba(0,240,255,0.5));animation:float 3s ease-in-out infinite;">🤖</div>
        <div class="sidebar-brand">SMART EMAIL AI</div>
        <div class="sidebar-tag">NLP-POWERED ASSISTANT</div>
    </div>""", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("#### ⚡ NAVIGATION")
    page = st.radio("",["📥 Inbox","📊 Analytics","🔍 Analyzer","📋 Compose"],label_visibility="collapsed")
    st.markdown("---")
    st.markdown("#### 🎛️ FILTERS")
    cat_filter = st.multiselect("Category",["🔴 Urgent","📅 Meeting Request","✅ Task Assignment","💬 General Info"],default=["🔴 Urgent","📅 Meeting Request","✅ Task Assignment","💬 General Info"])
    pri_filter = st.slider("Min Priority",1,10,1)
    read_filter = st.selectbox("Status",["All","Unread","Read"])
    st.markdown("---")
    stats = cat_stats(analyzed_emails)
    unread = sum(1 for e in analyzed_emails if not e.get("read",False))
    st.markdown(f"""<div style="color:#64748b;font-size:0.8rem;line-height:2.2;font-family:'JetBrains Mono',monospace;">
        <span style="color:#00f0ff;">▸</span> TOTAL <span style="color:#f1f5f9;float:right;">{len(analyzed_emails)}</span><br>
        <span style="color:#00f0ff;">▸</span> UNREAD <span style="color:#00f0ff;float:right;">{unread}</span><br>
        <span style="color:#ff0055;">▸</span> URGENT <span style="color:#ff0055;float:right;">{stats['🔴 Urgent']}</span><br>
        <span style="color:#00f0ff;">▸</span> MEETINGS <span style="color:#00f0ff;float:right;">{stats['📅 Meeting Request']}</span><br>
        <span style="color:#00ff88;">▸</span> TASKS <span style="color:#00ff88;float:right;">{stats['✅ Task Assignment']}</span><br>
        <span style="color:#8b5cf6;">▸</span> INFO <span style="color:#8b5cf6;float:right;">{stats['💬 General Info']}</span>
    </div>""", unsafe_allow_html=True)

# Filter emails
filtered = [e for e in analyzed_emails
    if e["analysis"]["classification"]["category"] in cat_filter
    and e["analysis"]["priority"]["score"] >= pri_filter
    and (read_filter=="All" or (read_filter=="Unread" and not e.get("read",False)) or (read_filter=="Read" and e.get("read",False)))]

# ═══════════════════════ INBOX PAGE ═══════════════════════
if page == "📥 Inbox":
    st.markdown("""<div class="hero-banner">
        <div class="hero-title">AI SMART EMAIL ASSISTANT</div>
        <div class="hero-sub">Neural classification • Priority intelligence • Auto-reply synthesis</div>
        <div class="hero-badge">⚡ SYSTEM ONLINE — NLP ENGINE ACTIVE</div>
    </div>""", unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    crit = sum(1 for e in filtered if "Critical" in e["analysis"]["priority"]["label"])
    unr = sum(1 for e in filtered if not e.get("read",False))
    avg_pri = sum(e["analysis"]["priority"]["score"] for e in filtered)/max(len(filtered),1)
    for col,icon,val,lab in [(c1,"📨",len(filtered),"TOTAL"),(c2,"🔴",crit,"CRITICAL"),(c3,"⏳",unr,"UNREAD"),(c4,"🧠",f"{avg_pri:.1f}","AVG PRIORITY")]:
        with col: st.markdown(f'<div class="neon-card"><div class="icon">{icon}</div><div class="value">{val}</div><div class="label">{lab}</div></div>',unsafe_allow_html=True)

    st.markdown("<br>",unsafe_allow_html=True)
    col_list, col_detail = st.columns([1,1.5])

    with col_list:
        st.markdown("### 📥 INCOMING SIGNALS")
        if not filtered:
            st.info("No emails match filters.")
        for email in filtered:
            a = email["analysis"]; cc = get_cat_class(a["classification"]["category"])
            bc = get_badge(a["classification"]["category"]); pb = get_pri_badge(a["priority"]["label"])
            ud = '<span class="unread-dot"></span>' if not email.get("read",False) else ""
            pv = email["body"][:90].replace("\n"," ").strip()+"..."
            st.markdown(f"""<div class="email-card {cc}">
                <div class="email-from">{ud}{email['from_name']}</div>
                <div class="email-subject">{email['subject'][:65]}</div>
                <div class="email-preview">{pv}</div>
                <div class="email-meta"><span><span class="badge {bc}">{a['classification']['category']}</span>&nbsp;<span class="badge {pb}">{a['priority']['label']}</span></span>
                <span style="color:#475569;font-size:0.75rem;font-family:'JetBrains Mono',monospace;">{fmt_date(email['date'])}</span></div>
            </div>""",unsafe_allow_html=True)
            if st.button("⚡ Analyze",key=f"b_{email['id']}",use_container_width=True):
                st.session_state.selected_email_id = email["id"]

    with col_detail:
        sel = st.session_state.selected_email_id
        em = next((e for e in analyzed_emails if e["id"]==sel),None) if sel else None
        if em:
            a = em["analysis"]
            st.markdown("### 🧠 AI ANALYSIS")
            st.markdown(f"""<div class="glass-panel">
                <div class="panel-title">📧 SIGNAL SOURCE</div>
                <div style="color:#00f0ff;font-size:0.9rem;font-weight:600;">{em['from_name']}</div>
                <div style="color:#f1f5f9;font-size:1.1rem;font-weight:700;margin:8px 0;">{em['subject']}</div>
                <div style="color:#475569;font-size:0.8rem;font-family:'JetBrains Mono',monospace;">{fmt_date(em['date'])}</div>
            </div>""",unsafe_allow_html=True)

            ac1,ac2,ac3 = st.columns(3)
            cat=a["classification"]["category"]; conf=a["classification"]["confidence"]; pri=a["priority"]
            with ac1: st.markdown(f'<div class="neon-card"><div class="label">CATEGORY</div><div style="font-size:1.1rem;font-weight:700;color:#f1f5f9;margin:10px 0;">{cat}</div><div style="color:#00f0ff;font-family:Orbitron,monospace;font-size:1rem;">{conf:.0%}</div></div>',unsafe_allow_html=True)
            with ac2: st.markdown(f'<div class="neon-card"><div class="label">PRIORITY</div><div class="value" style="font-size:2rem;">{pri["score"]}/10</div><div class="badge {get_pri_badge(pri["label"])}">{pri["label"]}</div></div>',unsafe_allow_html=True)
            atts=em.get("attachments",[])
            with ac3: st.markdown(f'<div class="neon-card"><div class="label">ATTACHMENTS</div><div class="value" style="font-size:2rem;">{len(atts)}</div><div style="color:#64748b;font-size:0.75rem;">{"files" if len(atts)!=1 else "file"}</div></div>',unsafe_allow_html=True)

            with st.expander("📊 Confidence Matrix",expanded=False):
                for cn,sv in sorted(a["classification"]["all_scores"].items(),key=lambda x:x[1],reverse=True):
                    c1_,c2_ = st.columns([1,2])
                    with c1_: st.markdown(f"**{cn}**")
                    with c2_: st.progress(sv)

            st.markdown(f'<div class="glass-panel"><div class="panel-title">📝 AI DIGEST</div><div class="panel-text">{a["summary"]}</div></div>',unsafe_allow_html=True)
            with st.expander("📄 Raw Signal Content",expanded=False): st.text(em["body"])

            st.markdown("### 💬 GENERATED RESPONSES")
            for i,r in enumerate(a["suggested_replies"]):
                st.markdown(f'<div class="reply-card"><div class="reply-tone">⚡ {r["tone"]}</div><div class="reply-text">{r["text"]}</div></div>',unsafe_allow_html=True)
                cx,cy = st.columns(2)
                with cx:
                    if st.button(f"📋 Copy",key=f"cp_{sel}_{i}"): st.success("✅ Copied!")
                with cy:
                    if st.button(f"✏️ Edit",key=f"ed_{sel}_{i}"): st.session_state[f"er_{sel}"]=r["text"]
                st.markdown("")
            if f"er_{sel}" in st.session_state:
                st.markdown("### ✏️ COMPOSE")
                edited=st.text_area("",value=st.session_state[f"er_{sel}"],height=180,key=f"ta_{sel}")
                if st.button("📤 Transmit Reply",key=f"snd_{sel}",type="primary"): st.success("✅ Transmitted!"); st.balloons()
        else:
            st.markdown("""<div class="glass-panel" style="text-align:center;padding:80px;">
                <div style="font-size:4rem;animation:float 3s ease-in-out infinite;filter:drop-shadow(0 0 20px rgba(0,240,255,0.4));">📡</div>
                <div style="color:#64748b;font-size:1rem;margin-top:16px;font-family:'JetBrains Mono',monospace;">AWAITING SIGNAL SELECTION</div>
                <div style="color:#475569;font-size:0.8rem;margin-top:8px;">Select an email to activate AI analysis</div>
            </div>""",unsafe_allow_html=True)

# ═══════════════════════ ANALYTICS PAGE ═══════════════════════
elif page == "📊 Analytics":
    st.markdown("""<div class="hero-banner">
        <div class="hero-title">ANALYTICS ENGINE</div>
        <div class="hero-sub">Real-time intelligence metrics and pattern analysis</div>
        <div class="hero-badge">📊 DASHBOARD ACTIVE — DATA STREAM ONLINE</div>
    </div>""",unsafe_allow_html=True)

    stats = cat_stats(analyzed_emails)
    NEON = {"🔴 Urgent":"#ff0055","📅 Meeting Request":"#00f0ff","✅ Task Assignment":"#00ff88","💬 General Info":"#8b5cf6"}

    ch1,ch2 = st.columns(2)
    with ch1:
        fig=go.Figure(data=[go.Pie(labels=list(stats.keys()),values=list(stats.values()),hole=0.6,
            marker=dict(colors=list(NEON.values()),line=dict(color='rgba(0,0,0,0.8)',width=2)),
            textinfo="label+percent",textfont=dict(size=11,color="#e2e8f0",family="JetBrains Mono"),
            hovertemplate="<b>%{label}</b><br>Count: %{value}<br>%{percent}<extra></extra>")])
        fig.update_layout(title=dict(text="⬡ CATEGORY MATRIX",font=dict(color="#00f0ff",size=14,family="Orbitron")),
            paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font=dict(color="#94a3b8"),
            legend=dict(font=dict(color="#e2e8f0",family="JetBrains Mono",size=10)),height=420,
            annotations=[dict(text=f"<b>{len(analyzed_emails)}</b><br>TOTAL",x=0.5,y=0.5,font=dict(size=20,color="#00f0ff",family="Orbitron"),showarrow=False)])
        st.plotly_chart(fig,use_container_width=True)

    with ch2:
        pc = {"🔴 Critical":0,"🟡 High":0,"🟢 Medium":0,"⚪ Low":0}
        for e in analyzed_emails:
            l=e["analysis"]["priority"]["label"]
            if l in pc: pc[l]+=1
        fig2=go.Figure(data=[go.Bar(x=list(pc.keys()),y=list(pc.values()),
            marker=dict(color=["#ff0055","#ffaa00","#00ff88","#4a5568"],line=dict(color=["rgba(255,0,85,0.5)","rgba(255,170,0,0.5)","rgba(0,255,136,0.5)","rgba(74,85,104,0.5)"],width=1)),
            text=list(pc.values()),textposition="auto",textfont=dict(color="#f1f5f9",size=16,family="Orbitron"))])
        fig2.update_layout(title=dict(text="⚡ PRIORITY DISTRIBUTION",font=dict(color="#00f0ff",size=14,family="Orbitron")),
            paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font=dict(color="#94a3b8"),
            xaxis=dict(gridcolor="rgba(0,240,255,0.03)"),yaxis=dict(gridcolor="rgba(0,240,255,0.06)",title=dict(text="COUNT",font=dict(family="JetBrains Mono"))),height=420)
        st.plotly_chart(fig2,use_container_width=True)

    st.markdown("---")
    ch3,ch4 = st.columns(2)

    with ch3:
        sc={}
        for e in analyzed_emails:
            s=e["from_name"].split("(")[0].strip(); sc[s]=sc.get(s,0)+1
        top=dict(sorted(sc.items(),key=lambda x:x[1],reverse=True)[:8])
        fig3=go.Figure(data=[go.Bar(x=list(top.values()),y=list(top.keys()),orientation='h',
            marker=dict(color=list(top.values()),colorscale=[[0,"#0a0e27"],[0.3,"#00f0ff"],[0.7,"#8b5cf6"],[1,"#ec4899"]]),
            text=list(top.values()),textposition="auto",textfont=dict(color="#f1f5f9",size=13,family="Orbitron"))])
        fig3.update_layout(title=dict(text="👤 SENDER FREQUENCY",font=dict(color="#00f0ff",size=14,family="Orbitron")),
            paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font=dict(color="#94a3b8",family="JetBrains Mono"),
            xaxis=dict(gridcolor="rgba(0,240,255,0.06)",title="SIGNALS"),yaxis=dict(gridcolor="rgba(0,240,255,0.03)"),height=420)
        st.plotly_chart(fig3,use_container_width=True)

    with ch4:
        cp={}
        for e in analyzed_emails:
            c=e["analysis"]["classification"]["category"]
            if c not in cp: cp[c]=[]
            cp[c].append(e["analysis"]["priority"]["score"])
        ap={k:sum(v)/len(v) for k,v in cp.items()}
        cats=list(ap.keys()); vals=list(ap.values()); vals.append(vals[0]); cats_c=cats+[cats[0]]
        fig4=go.Figure()
        fig4.add_trace(go.Scatterpolar(r=vals,theta=cats_c,fill='toself',
            fillcolor='rgba(0,240,255,0.08)',line=dict(color='#00f0ff',width=2),
            marker=dict(color='#00f0ff',size=8,symbol='diamond',line=dict(color='rgba(0,240,255,0.5)',width=2))))
        fig4.update_layout(title=dict(text="🎯 PRIORITY RADAR",font=dict(color="#00f0ff",size=14,family="Orbitron")),
            paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font=dict(color="#94a3b8",family="JetBrains Mono"),
            polar=dict(bgcolor="rgba(0,0,0,0)",radialaxis=dict(gridcolor="rgba(0,240,255,0.08)",range=[0,10],tickfont=dict(color="#475569")),
            angularaxis=dict(gridcolor="rgba(0,240,255,0.08)")),height=420)
        st.plotly_chart(fig4,use_container_width=True)

    st.markdown("---")
    st.markdown("### 📋 COMPLETE ANALYSIS REPORT")
    td=[]
    for e in analyzed_emails:
        a=e["analysis"]
        td.append({"Sender":e["from_name"],"Subject":e["subject"][:55]+"..." if len(e["subject"])>55 else e["subject"],
            "Category":a["classification"]["category"],"Priority":f'{a["priority"]["score"]}/10',
            "Level":a["priority"]["label"],"Confidence":f'{a["classification"]["confidence"]:.0%}',
            "Summary":a["summary"][:70]+"..." if len(a["summary"])>70 else a["summary"]})
    st.dataframe(pd.DataFrame(td),use_container_width=True,height=450,
        column_config={"Sender":st.column_config.TextColumn(width="medium"),"Subject":st.column_config.TextColumn(width="large"),
            "Category":st.column_config.TextColumn(width="small"),"Priority":st.column_config.TextColumn(width="small"),
            "Level":st.column_config.TextColumn(width="small"),"Confidence":st.column_config.TextColumn(width="small"),
            "Summary":st.column_config.TextColumn(width="large")})

# ═══════════════════════ ANALYZER PAGE ═══════════════════════
elif page == "🔍 Analyzer":
    st.markdown("""<div class="hero-banner">
        <div class="hero-title">REAL-TIME ANALYZER</div>
        <div class="hero-sub">Paste any email for instant neural classification</div>
        <div class="hero-badge">🔍 DEEP SCAN MODE — READY</div>
    </div>""",unsafe_allow_html=True)

    ci,co = st.columns([1,1])
    with ci:
        st.markdown("### ✉️ INPUT SIGNAL")
        cf=st.text_input("From",placeholder="sender@example.com")
        cn=st.text_input("Name",placeholder="John Doe")
        cs=st.text_input("Subject",placeholder="Enter subject...")
        cb=st.text_area("Body",placeholder="Paste email content...",height=300)
        btn=st.button("🧠 NEURAL SCAN",type="primary",use_container_width=True)

    with co:
        if btn and cs and cb:
            r=analyze_email({"id":999,"from":cf or"user@example.com","from_name":cn or"Unknown",
                "to":"you@example.com","subject":cs,"body":cb,"date":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"read":False,"attachments":[]})
            st.markdown("### 🧠 SCAN RESULTS")
            r1,r2=st.columns(2)
            with r1:
                cat=r["classification"]["category"]; conf=r["classification"]["confidence"]
                st.markdown(f'<div class="neon-card"><div class="label">CATEGORY</div><div style="font-size:1.2rem;font-weight:700;color:#f1f5f9;margin:10px 0;">{cat}</div><div style="color:#00f0ff;font-family:Orbitron,monospace;">{conf:.0%}</div></div>',unsafe_allow_html=True)
            with r2:
                p=r["priority"]
                st.markdown(f'<div class="neon-card"><div class="label">PRIORITY</div><div class="value" style="font-size:2rem;">{p["score"]}/10</div><div class="badge {get_pri_badge(p["label"])}">{p["label"]}</div></div>',unsafe_allow_html=True)
            for cn2,sv in sorted(r["classification"]["all_scores"].items(),key=lambda x:x[1],reverse=True):
                c1_,c2_=st.columns([1,2])
                with c1_: st.markdown(f"**{cn2}**")
                with c2_: st.progress(sv)
            st.markdown(f'<div class="glass-panel"><div class="panel-title">📝 DIGEST</div><div class="panel-text">{r["summary"]}</div></div>',unsafe_allow_html=True)
            st.markdown("### 💬 RESPONSES")
            for rp in r["suggested_replies"]:
                st.markdown(f'<div class="reply-card"><div class="reply-tone">⚡ {rp["tone"]}</div><div class="reply-text">{rp["text"]}</div></div>',unsafe_allow_html=True)
        elif btn: st.warning("⚠️ Enter subject and body.")
        else:
            st.markdown("""<div class="glass-panel" style="text-align:center;padding:100px;">
                <div style="font-size:4rem;animation:float 3s ease-in-out infinite;filter:drop-shadow(0 0 25px rgba(139,92,246,0.5));">🔬</div>
                <div style="color:#8b5cf6;font-size:1rem;margin-top:16px;font-family:'Orbitron',monospace;">SCANNER IDLE</div>
                <div style="color:#475569;font-size:0.8rem;margin-top:8px;">Input an email signal to begin analysis</div>
            </div>""",unsafe_allow_html=True)

# ═══════════════════════ COMPOSE PAGE ═══════════════════════
elif page == "📋 Compose":
    st.markdown("""<div class="hero-banner">
        <div class="hero-title">COMPOSE ENGINE</div>
        <div class="hero-sub">AI-assisted reply drafting with neural tone synthesis</div>
        <div class="hero-badge">📋 READY TO COMPOSE</div>
    </div>""",unsafe_allow_html=True)

    opts={f"{e['from_name']} — {e['subject'][:55]}":e for e in analyzed_emails}
    sel_opt=st.selectbox("Select email signal:",list(opts.keys()))
    if sel_opt:
        em=opts[sel_opt]; a=em["analysis"]
        co1,co2=st.columns([1,1])
        with co1:
            st.markdown("### 📧 ORIGINAL SIGNAL")
            st.markdown(f"""<div class="glass-panel">
                <div style="color:#00f0ff;font-weight:700;margin-bottom:12px;font-family:'JetBrains Mono',monospace;">{em['subject']}</div>
                <div style="color:#475569;font-size:0.8rem;margin-bottom:16px;font-family:'JetBrains Mono',monospace;">FROM: {em['from_name']} | {fmt_date(em['date'])}</div>
                <div style="color:rgba(203,213,225,0.8);font-size:0.85rem;line-height:1.7;white-space:pre-line;">{em['body'][:450]}{'...' if len(em['body'])>450 else ''}</div>
            </div>""",unsafe_allow_html=True)
            st.markdown(f"""<div class="glass-panel" style="text-align:center;">
                <div style="display:flex;gap:30px;justify-content:center;">
                    <div><div class="panel-title">CATEGORY</div><div style="color:#f1f5f9;font-weight:600;">{a['classification']['category']}</div></div>
                    <div><div class="panel-title">PRIORITY</div><div style="color:#f1f5f9;font-weight:600;">{a['priority']['label']}</div></div>
                </div>
            </div>""",unsafe_allow_html=True)
        with co2:
            st.markdown("### 💬 NEURAL RESPONSES")
            replies=a["suggested_replies"]; tones=[r["tone"] for r in replies]
            tone=st.radio("Tone:",tones,horizontal=True)
            sr=next((r for r in replies if r["tone"]==tone),replies[0])
            fr=st.text_area("",value=sr["text"],height=280,key="compose_ta")
            b1,b2,b3=st.columns(3)
            with b1:
                if st.button("📤 TRANSMIT",type="primary",use_container_width=True): st.success("✅ Transmitted!"); st.balloons()
            with b2:
                if st.button("💾 SAVE",use_container_width=True): st.info("📝 Draft saved!")
            with b3:
                if st.button("🗑️ DISCARD",use_container_width=True): st.warning("Discarded.")

# Footer
st.markdown("---")
st.markdown("""<div style="text-align:center;padding:20px 0;">
    <div style="font-family:'Orbitron',monospace;font-size:0.8rem;background:linear-gradient(135deg,#00f0ff,#8b5cf6);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">
        AI SMART EMAIL ASSISTANT v2.0
    </div>
    <div style="color:#1e293b;font-size:0.65rem;margin-top:4px;font-family:'JetBrains Mono',monospace;letter-spacing:2px;">
        NEURAL CLASSIFICATION • PRIORITY INTELLIGENCE • AUTO-REPLY SYNTHESIS
    </div>
</div>""",unsafe_allow_html=True)
