import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy New Year 2027 ✨",
    page_icon="🫂",
    layout="centered",
)

# Session state for counters & music
if "forgive_count" not in st.session_state:
    st.session_state.forgive_count = 0
if "hug_count" not in st.session_state:
    st.session_state.hug_count = 0
if "music_on" not in st.session_state:
    st.session_state.music_on = False

THEMES = {
    "Soft Romantic": {
        "bg": "linear-gradient(135deg, #fff1f5 0%, #fff8ec 50%, #fce7f3 100%)",
        "card_bg": "rgba(255, 255, 255, 0.94)",
        "border": "#ffd6e0",
        "accent": "#8b1e3f",
        "text": "#2d2427",
        "shadow": "0 14px 36px rgba(139, 30, 63, 0.14)",
    },
    "Minimal": {
        "bg": "linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%)",
        "card_bg": "#ffffff",
        "border": "#e2e8f0",
        "accent": "#0f172a",
        "text": "#334155",
        "shadow": "0 10px 28px rgba(15, 23, 42, 0.08)",
    },
    "Playful": {
        "bg": "linear-gradient(135deg, #fef3c7 0%, #fce7f3 50%, #e0e7ff 100%)",
        "card_bg": "rgba(255, 255, 255, 0.95)",
        "border": "#f9a8d4",
        "accent": "#be185d",
        "text": "#1f2937",
        "shadow": "0 14px 36px rgba(190, 24, 93, 0.16)",
    },
}

# Top controls: Theme toggle + Music toggle
top_left, top_right = st.columns([3, 1])
with top_left:
    theme_name = st.radio(
        "Vibe / Theme",
        list(THEMES.keys()),
        horizontal=True,
        label_visibility="collapsed",
    )
with top_right:
    music_label = "🎵 Music On" if st.session_state.music_on else "🔇 Music Off"
    if st.button(music_label, use_container_width=True):
        st.session_state.music_on = not st.session_state.music_on
        st.rerun()

t = THEMES[theme_name]

st.markdown(
    f"""
    <style>
    .stApp {{
        background: {t["bg"]};
    }}
    .card {{
        background: {t["card_bg"]};
        border: 1.5px solid {t["border"]};
        border-radius: 24px;
        padding: 40px 30px;
        text-align: center;
        box-shadow: {t["shadow"]};
        margin-top: 16px;
    }}
    .title {{
        font-size: 2rem;
        font-weight: 700;
        color: {t["accent"]};
        line-height: 1.35;
        margin-bottom: 18px;
    }}
    .msg {{
        font-size: 1.1rem;
        line-height: 1.85;
        color: {t["text"]};
        margin: 12px 0 8px 0;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# Soft ambient melody via Web Audio API (plays after user toggles Music On)
if st.session_state.music_on:
    components.html(
        """
        <script>
        (function() {
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return;
            if (window.__rakhiMusicTimer) clearInterval(window.__rakhiMusicTimer);
            const ctx = new AudioCtx();
            const notes = [261.63, 329.63, 392.00, 523.25, 392.00, 329.63];
            let idx = 0;
            function playChime() {
                if (ctx.state === 'suspended') ctx.resume();
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'sine';
                osc.frequency.value = notes[idx % notes.length];
                gain.gain.setValueAtTime(0.001, ctx.currentTime);
                gain.gain.exponentialRampToValueAtTime(0.035, ctx.currentTime + 0.15);
                gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 1.4);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start();
                osc.stop(ctx.currentTime + 1.45);
                idx++;
            }
            playChime();
            window.__rakhiMusicTimer = setInterval(playChime, 1100);
        })();
        </script>
        """,
        height=0,
    )

# Main apology & New Year card
st.markdown(
    """
    <div class="card">
        <div class="title">Happy New Year 2027<br>Mera Rakhi Betuuu 🥺🫂</div>
        <div class="msg">
            I know that I am not perfect...😔 I end up making quite a few mistakes.<br>
            For all the mistakes I have made so far—I am sorry, Mera Baccha🥺.<br><br>
            <strong>Please, forgive My Mistakes.</strong>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

# Counters
m1, m2 = st.columns(2)
m1.metric("Forgive Counter 💖", st.session_state.forgive_count)
m2.metric("Hug Counter 🫂", st.session_state.hug_count)

# Action buttons
b1, b2 = st.columns(2)
with b1:
    if st.button("Maaf kar diya 🥺💖", use_container_width=True):
        st.session_state.forgive_count += 1
        if theme_name == "Playful":
            st.balloons()
        else:
            st.snow()
        st.success("Thank you Mera Baccha ❤️ Happy New Year 2027! ✨")
with b2:
    if st.button("Ek tight hug 🫂", use_container_width=True):
        st.session_state.hug_count += 1
        st.info("Warm hug received! Sab theek ho jayega 🫂✨")
