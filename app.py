
import streamlit as st
import anthropic

# ── Lapa ──────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SMU un MI — Skolotāja rīks",
    page_icon="🚀",
    layout="centered",
)

# ── Stils ─────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { max-width: 780px; }
    .block-container { padding-top: 2rem; padding-bottom: 3rem; }
    h1 { font-size: 1.6rem !important; }
    h2 { font-size: 1.2rem !important; color: #1a1a1a; }
    h3 { font-size: 1rem !important; }
    .stTabs [data-baseweb="tab"] { font-size: 0.95rem; font-weight: 500; }
    .tool-card {
        background: #f8f8f8;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.75rem;
        border-left: 4px solid #ccc;
    }
    .prompt-box {
        background: #f0f7ff;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        font-size: 0.9rem;
        border-left: 4px solid #4A90D9;
        margin-bottom: 1rem;
    }
    .warn-box {
        background: #fff8e1;
        border-radius: 10px;
        padding: 0.8rem 1.1rem;
        font-size: 0.88rem;
        border-left: 4px solid #F5A623;
        margin-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ── Virsraksts ────────────────────────────────────────────────────────────────
st.markdown("## 🚀 SMU un MI — Skolotāja rīks")
st.markdown(
    "*Izaugsmes kods 2025 · Ilona Geide · MIT RAISE AI Ambassador Latvijā*"
)
st.divider()

# ── Cilnes ────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(
    ["💡 Idejas novērtēšana", "📋 Veidnes", "🛠️ MI rīku karte"]
)

# ═══════════════════════════════════════════════════════════════════════════════
# CILNE 1 — IDEJAS NOVĒRTĒŠANA
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown("### Ievadi savu SMU ideju — MI novērtēs to 30 sekundēs")

    with st.form("idea_form"):
        idea = st.text_area(
            "SMU biznesa ideja",
            placeholder="Piemēram: Dabīgas sveces no latvijas augiem, mērķauditorija — tūristi Siguldā, cena 8–12 EUR...",
            height=120,
        )
        col1, col2, col3 = st.columns(3)
        with col1:
            students = st.number_input("Komandas lielums", 2, 10, 4)
        with col2:
            grade = st.selectbox("Klase", ["8. klase", "9. klase", "10. klase", "11. klase", "12. klase"])
        with col3:
            budget = st.number_input("Budžets (EUR)", 20, 500, 60, step=10)

        mode = st.radio(
            "Ko vēlies saņemt?",
            ["Pilns novērtējums (SWOT + riski + ieteikumi)",
             "Ātrais pārskats (2 min lasīšanai)",
             "Idejas konkretizācija (5 produktu varianti)"],
            horizontal=False,
        )
        submitted = st.form_submit_button("✨ Novērtēt ar MI", use_container_width=True)

    if submitted:
        if not idea.strip():
            st.warning("Lūdzu, ievadi biznesa idejas aprakstu!")
        else:
            # Prompt veidošana
            if "Pilns novērtējums" in mode:
                prompt = f"""Tu esi pieredzējis uzņēmējdarbības pedagogs un SMU eksperts Latvijā.

SMU komandas ideja: {idea}
Komandas lielums: {students} skolēni, {grade}
Budžets: {budget} EUR

Novērtē šo ideju ar šādu struktūru:

**1. SWOT analīze** (4 punkti katrā kvadrantā, ņem vērā skolēnu ierobežojumus)

**2. Realizējamība** — vai šī ideja ir reālistiska šai komandai? (1–2 teikumi)

**3. Galvenie riski** — 3 konkrēti riski ar risinājuma ieteikumu katram

**4. Ieteikumi** — 3 konkrēti soļi, ko darīt nākamajā nedēļā

Tonis: atbalstošs, konkrēts, bez liekām frāzēm. Latviešu valodā."""

            elif "Ātrais pārskats" in mode:
                prompt = f"""Tu esi SMU skolotājs ar daudzgadīgu pieredzi.

SMU ideja: {idea}
Komanda: {students} skolēni, {grade}, budžets {budget} EUR

Sniedz ātru pārskatu — maksimāli 150 vārdi:
- Vai ideja ir realizējama? (Jā/Nē/Daļēji — un kāpēc 1 teikumā)
- 2 stiprās puses
- 2 galvenie riski
- 1 svarīgākais nākamais solis

Latviešu valodā, konkrēti."""

            else:  # Idejas konkretizācija
                prompt = f"""Tu esi uzņēmējdarbības eksperts.

Sākotnējā SMU ideja: {idea}
Komanda: {students} skolēni, {grade}, budžets {budget} EUR

Piedāvā 5 konkrētus produktu vai pakalpojumu variantus, kas balstīti uz šo ideju.
Katram variantam norādi:
- Nosaukums
- Ko tieši pārdodam (konkrēts produkts/pakalpojums)
- Klientu portrets (kas pirks un kāpēc)
- Ieteicamā cena
- Pārdošanas vieta/kanāls

Latviešu valodā. Varianti lai ir dažādi un radoši."""

            # API izsaukums
            try:
                client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
                with st.spinner("MI analizē ideju..."):
                    response = client.messages.create(
                        model="claude-sonnet-4-20250514",
                        max_tokens=1200,
                        messages=[{"role": "user", "content": prompt}]
                    )
                result = response.content[0].text
                st.success("✅ Gatavs!")
                st.markdown(result)
                st.markdown("""<div class='warn-box'>
                    ⚠️ <strong>Atceries:</strong> MI var halucinēt statistiku un tirgus datus.
                    Konkrētus skaitļus vienmēr pārbaudi papildu avotos.
                    </div>""", unsafe_allow_html=True)
                st.download_button(
                    "⬇️ Lejupielādēt kā tekstu",
                    data=result,
                    file_name="smu_novertejums.txt",
                    mime="text/plain",
                )
            except Exception as e:
                st.error(f"Kļūda savienojoties ar MI: {e}")

# ═══════════════════════════════════════════════════════════════════════════════
# CILNE 2 — VEIDNES
# ═══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("### Gatavās uzvednes — kopē un lieto tieši")
    st.markdown("Izvēlies situāciju, kopē uzvedni un ieliec Claude vai ChatGPT.")

    templates = {
        "📄 Biznesa plāna ātrnovērtējums": {
            "desc": "Ietaupa 15–17 min katram darbam. Lieto pirms atsauksmes sniegšanas.",
            "color": "#4A90D9",
            "text": """Tu esi pieredzējis uzņēmējdarbības pedagogs. Šeit ir SMU komandas biznesa plāns:

[IEVIETO BIZNESA PLĀNA TEKSTU]

Izvērtē to pēc šādiem kritērijiem:
1. Vai mērķa tirgus ir skaidri definēts?
2. Vai cenu pamatojums ir loģisks?
3. Vai finanšu prognozes ir reālistiskas?
4. Kādi ir 3 galvenie riski?

Katram punktam dod konkrētus, konstruktīvus ieteikumus.
Tonis — atbalstošs, bet godīgs. Atbildi latviski."""
        },
        "💡 Idejas izvērtējums pirms plāna": {
            "desc": "Novērš 20 min diskusiju par nerealizējamu ideju.",
            "color": "#43A047",
            "text": """SMU komanda grib realizēt šādu ideju:
[ĪSS IDEJAS APRAKSTS]

Komandā ir [SKAITS] skolēni, [KLASE], budžets [EUR].

Vai šī ideja ir realizējama šajos apstākļos?
Norādi:
- 3 spēcīgākos argumentus "par"
- 3 argumentus "pret" vai riskus
- Ko vajadzētu precizēt pirms biznesa plāna rakstīšanas

Atbildi latviski, konkrēti, bez liekām frāzēm."""
        },
        "📊 Starpposma atsauksmes": {
            "desc": "Visām komandām vienā vakarā. Strukturēta atgriezeniskā saite.",
            "color": "#8E24AA",
            "text": """Šeit ir SMU komandas "[KOMANDAS NOSAUKUMS]" progresa atskaite:
[IEVIETO ATSKAITES TEKSTU]

Viņi ir [N.] nedēļā no [KOPĀ] nedēļām.

Salīdzini ar tipiskām SMU attīstības fāzēm un norādi:
- Ko komanda dara labi
- Kur ir kavēšanās vai neskaidrību riski
- 2 konkrēti soļi nākamajai nedēļai

Tonis — motivējošs. Atbildi latviski."""
        },
        "📋 SWOT analīze no idejas": {
            "desc": "Kā skolēnu uzdevums vai skolotāja pārbaudes rīks.",
            "color": "#F5A623",
            "text": """Sagatavo SWOT analīzi šādai SMU biznesa idejai:

[IDEJAS APRAKSTS — produkts, cena, mērķauditorija, pārdošanas kanāls]

Komanda — [SKAITS] skolēni ar [EUR] budžetu.

Katram SWOT kvadrantam 3–4 konkrēti punkti.
Ņem vērā, ka realizētāji ir skolēni ar ierobežotu laiku un budžetu.
Atbildi latviski."""
        },
        "🎤 Prezentācijas pārbaude": {
            "desc": "Skolēni pārbauda paši pirms atnākt pie tevis.",
            "color": "#E91E63",
            "text": """Šeit ir mūsu SMU prezentācijas teksts investoriem:

[IEVIETO PREZENTĀCIJAS TEKSTU]

Pārbaudi, vai esam atbildējuši uz šiem jautājumiem:
1. Kādu problēmu risinām?
2. Kāpēc tieši mēs?
3. Kāda ir naudas plūsma?
4. Kas mūs atšķir no konkurentiem?

Norādi, kur trūkst pārliecinātības un ko konkrēti pievienot.
Atbildi latviski."""
        },
    }

    for name, data in templates.items():
        with st.expander(name):
            st.markdown(f"*{data['desc']}*")
            st.code(data["text"], language=None)
            st.markdown(
                f"👉 Kopē tekstu augstāk un ieliec "
                f"[claude.ai](https://claude.ai) vai "
                f"[chatgpt.com](https://chatgpt.com)"
            )

# ═══════════════════════════════════════════════════════════════════════════════
# CILNE 3 — RĪKU KARTE
# ═══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("### MI rīku karte SMU skolotājam")
    st.markdown("5 rīki · katrs dara ko citu · sāc ar pirmajiem diviem")

    tools = [
        {
            "icon": "🧠",
            "name": "Claude",
            "url": "https://claude.ai",
            "tag": "Domāšana + teksts",
            "color": "#4A90D9",
            "desc": "Biznesa plāna novērtēšana, SWOT, atsauksmes, ideju konkretizēšana. Vislabāk strādā ar gariem, sarežģītiem uzdevumiem.",
            "example": '"Novērtē šo SMU biznesa plānu pēc 4 kritērijiem..."',
            "link_text": "Atvērt Claude →"
        },
        {
            "icon": "💬",
            "name": "ChatGPT",
            "url": "https://chatgpt.com",
            "tag": "Idejas + plānošana",
            "color": "#43A047",
            "desc": "Ātri ideju varianti, satura plāni, produktu nosaukumi. Labi iesācējiem — intuitīvs un ātrs.",
            "example": '"Piedāvā 5 SMU idejas skolēniem ar 50 EUR budžetu..."',
            "link_text": "Atvērt ChatGPT →"
        },
        {
            "icon": "🔍",
            "name": "Perplexity",
            "url": "https://perplexity.ai",
            "tag": "Tirgus dati",
            "color": "#F5A623",
            "desc": "Aktuāla informācija par tirgu, konkurentiem, cenām. Ar avotu norādēm un jaunākiem datiem nekā ChatGPT.",
            "example": '"Kāds ir auduma maisiņu tirgus Latvijā 2024–2025?"',
            "link_text": "Atvērt Perplexity →"
        },
        {
            "icon": "🎨",
            "name": "Canva AI",
            "url": "https://canva.com",
            "tag": "Vizuāļi + dizains",
            "color": "#8E24AA",
            "desc": "Logo varianti, etiķetes, prezentāciju slaidi, sociālo mediju grafika. Skolēni prot lietot bez mācīšanās.",
            "example": "Magic Write + Magic Design — apraksti produktu, saņem dizainu",
            "link_text": "Atvērt Canva →"
        },
        {
            "icon": "📊",
            "name": "Gamma.app",
            "url": "https://gamma.app",
            "tag": "Prezentācijas",
            "color": "#E91E63",
            "desc": "No teksta automātiski ģenerē prezentācijas slaidus. Lieto pēdējā posmā — kad saturs jau ir gatavs.",
            "example": "Ievieto biznesa plāna tekstu → izvēlies dizainu → saņem prezentāciju",
            "link_text": "Atvērt Gamma →"
        },
    ]

    for t in tools:
        st.markdown(f"""
        <div class='tool-card' style='border-left-color: {t["color"]}'>
            <strong>{t["icon"]} {t["name"]}</strong>
            &nbsp;<span style='background:{t["color"]}22; color:{t["color"]};
            font-size:0.78rem; padding:2px 8px; border-radius:20px;
            font-weight:500;'>{t["tag"]}</span><br>
            <span style='font-size:0.9rem; color:#444;'>{t["desc"]}</span><br>
            <span style='font-size:0.82rem; color:#666; font-style:italic;'>
            Piemērs: {t["example"]}</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"[{t['link_text']}]({t['url']})")
        st.write("")

    st.markdown("""<div class='warn-box'>
        ⚠️ <strong>Svarīgi:</strong> Perplexity un ChatGPT var dot neprecīzus skaitļus
        par Latvijas tirgu. Vienmēr lūdziet skolēniem verificēt konkrētus faktus
        papildu avotos.
        </div>""", unsafe_allow_html=True)

# ── Kājene ────────────────────────────────────────────────────────────────────
st.divider()
st.markdown(
    "<center><small>Ilona Geide · MIT RAISE AI Ambassador Latvijā · "
    "JA Latvia 'Izaugsmes kods' 2025</small></center>",
    unsafe_allow_html=True
)
