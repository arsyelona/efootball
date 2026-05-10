import streamlit as st
import math

# Konfigurasi Halaman
st.set_page_config(page_title="eFootball Tracker", page_icon="⚽", layout="centered")

# --- DATA PLAYSTYLE ---
playstyles = {
    "Goal Poacher": {
        "desc": "A predatory striker who operates on the shoulder of the last defender, always ready to pounce on scoring opportunities.",
        "pos": ["CF"], "type": "finisher"},
    "Dummy Runner": {"desc": "A forward who attracts defenders, creating space for teammates to exploit.",
                     "pos": ["CF", "SS", "AMF"], "type": "system"},
    "Fox in the Box": {
        "desc": "A striker who positions himself inside the opposition’s 18-yard box, waiting for the ball to finish chances.",
        "pos": ["CF"], "type": "finisher"},
    "Target Man": {
        "desc": "A physically strong striker who holds up play, shields the ball, and serves as the focal point of attack.",
        "pos": ["CF"], "type": "system"},
    "Deep-lying Forward": {
        "desc": "A forward who drops deeper to receive the ball, link play, and help create attacking moves.",
        "pos": ["CF", "SS"], "type": "system"},
    "Creative Playmaker": {
        "desc": "A vision-driven player who exploits openings in the defence to launch attacks and provide decisive passes.",
        "pos": ["SS", "RWF", "LWF", "AMF", "RMF", "LMF"], "type": "creator"},
    "Prolific Winger": {
        "desc": "A winger who positions himself wide to receive passes, occasionally cutting inside when the opportunity arises.",
        "pos": ["RWF", "LWF"], "type": "system"},
    "Roaming Flank": {"desc": "A wide player who frequently cuts inside from the flank to create goal-scoring chances.",
                      "pos": ["RWF", "LWF", "RMF", "LMF"], "type": "system"},
    "Cross Specialist": {
        "desc": "A player who hugs the touchline, waiting for the right moment to deliver accurate crosses.",
        "pos": ["RWF", "LWF", "RMF", "LMF"], "type": "creator"},
    "Classic No. 10": {
        "desc": "A traditional playmaker who operates near the penalty area, creating and finishing chances, while conserving stamina by avoiding unnecessary sprints.",
        "pos": ["SS", "AMF"], "type": "creator"},
    "Hole Player": {
        "desc": "A dynamic attacker who makes penetrating runs into the box when the team is in possession.",
        "pos": ["SS", "AMF", "RMF", "LMF", "CMF"], "type": "finisher"},
    "Box-to-Box": {
        "desc": "An all-action midfielder who tirelessly covers the pitch from one penalty area to the other for the full 90 minutes.",
        "pos": ["RMF", "LMF", "CMF", "DMF"], "type": "system"},
    "Anchor Man": {"desc": "A deep-lying midfielder who sits in front of the defence, protecting the backline.",
                   "pos": ["DMF"], "type": "system"},
    "The Destroyer": {
        "desc": "A tenacious player who disrupts opposition attacks through aggressive pressing and tough tackling.",
        "pos": ["CMF", "DMF", "CB"], "type": "system"},
    "Orchestrator": {"desc": "A player who positions himself deeper to dictate the tempo and initiate attacks.",
                     "pos": ["CMF", "DMF"], "type": "creator"},
    "Build Up": {
        "desc": "A centre-back who drops deep to collect the ball and initiate attacking plays, often using long passes.",
        "pos": ["CB"], "type": "system"},
    "Extra Frontman": {"desc": "An adventurous defender who pushes forward to join the attack whenever possible.",
                       "pos": ["CB"], "type": "system"},
    "Attacking Full-back": {
        "desc": "A full-back who actively pushes forward to join attacking plays when given the opportunity.",
        "pos": ["RB", "LB"], "type": "system"},
    "Defensive Full-back": {
        "desc": "A full-back who prioritises defensive stability and stays back rather than joining attacks.",
        "pos": ["RB", "LB"], "type": "system"},
    "Full-back Finisher": {
        "desc": "An adventurous full-back who joins attacks in central areas to get into goal-scoring positions.",
        "pos": ["RB", "LB"], "type": "finisher"},
    "Attacking Goalkeeper": {"desc": "A sweeper-keeper who leaves his line to cover space behind the defence.",
                             "pos": ["GK"], "type": "system"},
    "Defensive Goalkeeper": {
        "desc": "A goalkeeper who stays close to the goal line, focusing on shot-stopping and positioning.",
        "pos": ["GK"], "type": "system"}
}


# --- FUNGSI ALGORITMA ---
def get_rating(ratio, stat_type, pos):
    group = 1
    if pos in ["RWF", "LWF", "AMF", "RMF", "LMF"]:
        group = 2
    elif pos in ["CMF", "DMF"]:
        group = 3
    elif pos in ["CB", "RB", "LB"]:
        group = 4
    elif pos == "GK":
        group = 5

    if group == 5: return "S" if ratio > 0 else "E"

    if stat_type == "G":
        if group == 1: return "S" if ratio > 0.8 else "A" if ratio >= 0.6 else "B" if ratio >= 0.4 else "C" if ratio >= 0.2 else "D" if ratio >= 0.1 else "E"
        if group == 2: return "S" if ratio > 0.5 else "A" if ratio >= 0.35 else "B" if ratio >= 0.2 else "C" if ratio >= 0.1 else "D" if ratio >= 0.05 else "E"
        if group == 3: return "S" if ratio > 0.25 else "A" if ratio >= 0.15 else "B" if ratio >= 0.08 else "C" if ratio >= 0.04 else "D" if ratio >= 0.01 else "E"
        if group == 4: return "S" if ratio > 0.1 else "A" if ratio >= 0.05 else "B" if ratio >= 0.02 else "C" if ratio >= 0.01 else "D" if ratio > 0 else "E"

    elif stat_type == "A":
        if group == 1: return "S" if ratio > 0.4 else "A" if ratio >= 0.3 else "B" if ratio >= 0.2 else "C" if ratio >= 0.1 else "D" if ratio >= 0.05 else "E"
        if group == 2: return "S" if ratio > 0.5 else "A" if ratio >= 0.35 else "B" if ratio >= 0.2 else "C" if ratio >= 0.1 else "D" if ratio >= 0.05 else "E"
        if group == 3: return "S" if ratio > 0.35 else "A" if ratio >= 0.25 else "B" if ratio >= 0.15 else "C" if ratio >= 0.08 else "D" if ratio >= 0.04 else "E"
        if group == 4: return "S" if ratio > 0.2 else "A" if ratio >= 0.12 else "B" if ratio >= 0.06 else "C" if ratio >= 0.03 else "D" if ratio >= 0.01 else "E"

    elif stat_type == "GA":
        if group == 1: return "S" if ratio > 1.1 else "A" if ratio >= 0.85 else "B" if ratio >= 0.6 else "C" if ratio >= 0.35 else "D" if ratio >= 0.15 else "E"
        if group == 2: return "S" if ratio > 0.9 else "A" if ratio >= 0.7 else "B" if ratio >= 0.45 else "C" if ratio >= 0.25 else "D" if ratio >= 0.1 else "E"
        if group == 3: return "S" if ratio > 0.5 else "A" if ratio >= 0.35 else "B" if ratio >= 0.2 else "C" if ratio >= 0.1 else "D" if ratio >= 0.05 else "E"
        if group == 4: return "S" if ratio > 0.25 else "A" if ratio >= 0.15 else "B" if ratio >= 0.08 else "C" if ratio >= 0.04 else "D" if ratio >= 0.01 else "E"


def get_base_points(pos):
    if pos in ["CF", "SS"]: return {"g": 800, "a": 600}
    if pos in ["RWF", "LWF", "AMF"]: return {"g": 1000, "a": 800}
    if pos in ["RMF", "LMF", "CMF"]: return {"g": 1500, "a": 1200}
    if pos in ["DMF", "RB", "LB"]: return {"g": 3000, "a": 2000}
    if pos in ["CB"]: return {"g": 5000, "a": 3500}
    if pos == "GK": return {"g": 10000, "a": 10000}
    return {"g": 0, "a": 0}


def get_badge_color(rating):
    colors = {"S": "#fbbf24", "A": "#34d399", "B": "#60a5fa", "C": "#facc15", "D": "#f87171", "E": "#9ca3af"}
    return colors.get(rating, "#9ca3af")


# --- UI APLIKASI ---
st.title("⚽ eFootball Player Performance Tracker")
st.markdown("---")

# Menggunakan session_state untuk mengatur perpindahan halaman
if 'show_summary' not in st.session_state:
    st.session_state.show_summary = False

# HALAMAN INPUT
if not st.session_state.show_summary:
    st.subheader("Input Player Data")

    name = st.text_input("Player Name", placeholder="e.g., K. De Bruyne")

    ps_options = [""] + list(playstyles.keys())
    playstyle = st.selectbox("Playstyle", ps_options)

    if playstyle:
        ps_data = playstyles[playstyle]
        st.info(f"**Description:** {ps_data['desc']}  \n**Compatible Positions:** {', '.join(ps_data['pos'])}")

    col1, col2, col3 = st.columns(3)
    games = col1.number_input("Games Played", min_value=1, value=1, step=1)
    goals = col2.number_input("Goals", min_value=0, value=0, step=1)
    assists = col3.number_input("Assists", min_value=0, value=0, step=1)

    positions = ["CF", "SS", "RWF", "LWF", "AMF", "RMF", "LMF", "CMF", "DMF", "RB", "LB", "CB", "GK"]
    pos = st.selectbox("Position Played", [""] + positions)

    if st.button("Generate Summary", type="primary", use_container_width=True):
        if name and playstyle and pos:
            # Simpan data ke session state
            st.session_state.name = name
            st.session_state.playstyle = playstyle
            st.session_state.games = games
            st.session_state.goals = goals
            st.session_state.assists = assists
            st.session_state.pos = pos
            st.session_state.show_summary = True
            st.rerun()
        else:
            st.error("Pastikan Name, Playstyle, dan Position sudah terisi!")

# HALAMAN SUMMARY
else:
    st.subheader("Performance Summary")

    # Ambil data dari session
    name = st.session_state.name
    ps = st.session_state.playstyle
    games = st.session_state.games
    goals = st.session_state.goals
    assists = st.session_state.assists
    pos = st.session_state.pos

    # Kalkulasi
    g_ratio = goals / games
    a_ratio = assists / games
    ga_ratio = (goals + assists) / games

    ps_data = playstyles[ps]
    is_compatible = pos in ps_data["pos"]
    display_playstyle = ps if is_compatible else "No Playstyle"

    g_mod = 1.0
    a_mod = 1.0

    if is_compatible:
        if ps_data["type"] == "finisher":
            g_mod, a_mod = 0.85, 1.25
        elif ps_data["type"] == "creator":
            g_mod, a_mod = 1.25, 0.85

    base = get_base_points(pos)
    total_score = math.floor((g_ratio * (base["g"] * g_mod)) + (a_ratio * (base["a"] * a_mod)))
    total_score = min(total_score, 1000)

    r_g = get_rating(g_ratio, "G", pos)
    r_a = get_rating(a_ratio, "A", pos)
    r_ga = get_rating(ga_ratio, "GA", pos)

    # Layout Summary
    st.markdown(f"**Player Name:** {name}")
    st.markdown(f"**Playstyle:** {display_playstyle}")
    st.markdown(f"**Position:** {pos}")
    st.markdown(f"**Games Played:** {games}")
    st.markdown(f"**Goals / Assists:** {goals} / {assists}")

    st.markdown("---")


    # Custom HTML untuk Rating Badges (agar tampilannya nge-game banget)
    def render_stat_row(label, ratio, rating):
        color = get_badge_color(rating)
        shadow = "text-shadow: 0 0 5px rgba(251, 191, 36, 0.5);" if rating == "S" else ""
        return f"""
        <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
            <span style="color: #cbd5e1;">{label}</span>
            <div>
                <span style="font-weight: bold; margin-right: 10px;">{ratio:.2f}</span>
                <span style="background-color: #334155; padding: 2px 8px; border-radius: 4px; font-weight: bold; color: {color}; {shadow}">
                    {rating}
                </span>
            </div>
        </div>
        """


    st.markdown(render_stat_row("Goals/Game Ratio", g_ratio, r_g), unsafe_allow_html=True)
    st.markdown(render_stat_row("Assist/Game Ratio", a_ratio, r_a), unsafe_allow_html=True)
    st.markdown(render_stat_row("G/A/Game Ratio", ga_ratio, r_ga), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Menampilkan Total Score
    st.markdown(f"""
        <div style="text-align: center; padding: 20px; background: linear-gradient(145deg, #1e293b, #0f172a); border-radius: 8px; border: 1px solid #334155;">
            <div style="color: #8b949e; font-size: 14px; font-weight: bold; margin-bottom: 5px;">OVERALL SCORE</div>
            <div style="font-size: 48px; font-weight: 800; color: #facc15; margin: 0;">{total_score}</div>
            <div style="color: #64748b; font-size: 12px; margin-top: 5px;">Max Score: 1000</div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("⬅️ Back to Input", use_container_width=True):
        st.session_state.show_summary = False
        st.rerun()