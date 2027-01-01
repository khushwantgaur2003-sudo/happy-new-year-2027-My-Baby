import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy New Year 2027 ✨",
    page_icon="🫂",
    layout="centered",
)

if "forgive_count" not in st.session_state:
    st.session_state.forgive_count = 0
if "hug_count" not in st.session_state:
    st.session_state.hug_count = 0
if "music_on" not in st.session_state:
    st.session_state.music_on = False
if "love_live" not in st.session_state:
    st.session_state.love_live = False
if "show_surprise" not in st.session_state:
    st.session_state.show_surprise = False
if "show_promise" not in st.session_state:
    st.session_state.show_promise = False

THEMES = {
    "Soft Romantic": {
        "bg": "linear-gradient(135deg, #fff1f5 0%, #fff8ec 50%, #fce7f3 100%)",
        "border": "#ffd6e0",
        "accent": "#8b1e3f",
        "text": "#2d2427",
        "glow": "rgba(225, 29, 72, 0.25)",
    },
    "Minimal": {
        "bg": "linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%)",
        "border": "#e2e8f0",
        "accent": "#0f172a",
        "text": "#334155",
        "glow": "rgba(15, 23, 42, 0.16)",
    },
    "Playful": {
        "bg": "linear-gradient(135deg, #fef3c7 0%, #fce7f3 50%, #e0e7ff 100%)",
        "border": "#f9a8d4",
        "accent": "#be185d",
        "text": "#1f2937",
        "glow": "rgba(190, 24, 93, 0.28)",
    },
}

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
    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"],
    .stRadio label,
    .stRadio div {{
        color: {t["accent"]} !important;
    }}
    .note-box {{
        background: rgba(255, 255, 255, 0.92);
        border: 1.5px solid {t["border"]};
        border-radius: 18px;
        padding: 18px 20px;
        color: {t["text"]};
        font-size: 1.05rem;
        line-height: 1.7;
        text-align: center;
        box-shadow: 0 10px 24px {t["glow"]};
        margin-top: 12px;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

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

love_banner_display = "block" if st.session_state.love_live else "none"

components.html(
    f"""
    <div id="scene" style="perspective: 1100px; padding: 14px 8px; position: relative; overflow: hidden;">
        <div id="hearts-layer" style="position: fixed; inset: 0; pointer-events: none; z-index: 1;"></div>
        <div id="card3d" style="
            position: relative;
            z-index: 2;
            max-width: 560px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.94);
            border: 1.5px solid {t["border"]};
            border-radius: 26px;
            padding: 38px 28px;
            text-align: center;
            box-shadow: 0 20px 45px {t["glow"]};
            transform-style: preserve-3d;
            transition: transform 0.18s ease-out;
            font-family: 'Segoe UI', Arial, sans-serif;
        ">
            <div style="transform: translateZ(34px); font-size: 30px; font-weight: 800; color: {t["accent"]}; line-height: 1.3; margin-bottom: 14px;">
                Happy New Year 2027<br>Mera Rakhi Betuuu 🥺🫂
            </div>
            <div style="transform: translateZ(20px); font-size: 16.5px; line-height: 1.8; color: {t["text"]}; margin-bottom: 18px;">
                I know that I am not perfect...😔 I end up making quite a few mistakes.<br>
                For all the mistakes I have made so far—I am sorry, Mera Baccha🥺.<br><br>
                <strong>Please, forgive My Mistakes.</strong>
            </div>
            <div id="love-box" style="
                display: {love_banner_display};
                transform: translateZ(48px);
                margin-top: 14px;
                padding: 14px 18px;
                border-radius: 18px;
                background: linear-gradient(120deg, #ff4d6d, #ff85a1, #ff4d6d);
                background-size: 200% 200%;
                animation: pulseGlow 2.4s ease infinite;
                color: #ffffff;
                font-size: 22px;
                font-weight: 800;
                letter-spacing: 0.4px;
                box-shadow: 0 10px 28px rgba(255, 77, 109, 0.38);
            ">
                💖 I Love You, Mera Rakhi Betuuu 💖
            </div>
        </div>
    </div>

    <style>
        @keyframes pulseGlow {{
            0% {{ background-position: 0% 50%; transform: translateZ(48px) scale(1); }}
            50% {{ background-position: 100% 50%; transform: translateZ(56px) scale(1.03); }}
            100% {{ background-position: 0% 50%; transform: translateZ(48px) scale(1); }}
        }}
        @keyframes floatHeart {{
            0% {{ transform: translateY(100vh) scale(0.7) rotate(0deg); opacity: 0; }}
            20% {{ opacity: 0.9; }}
            100% {{ transform: translateY(-15vh) scale(1.25) rotate(22deg); opacity: 0; }}
        }}
    </style>

    <script>
        const card = document.getElementById('card3d');
        const scene = document.getElementById('scene');
        function handleMove(x, y) {{
            const rect = scene.getBoundingClientRect();
            const nx = (x - rect.left) / rect.width - 0.5;
            const ny = (y - rect.top) / rect.height - 0.5;
            card.style.transform = `rotateY(${{nx * 18}}deg) rotateX(${{-ny * 16}}deg)`;
        }}
        scene.addEventListener('mousemove', (e) => handleMove(e.clientX, e.clientY));
        scene.addEventListener('touchmove', (e) => {{
            if (e.touches.length) handleMove(e.touches[0].clientX, e.touches[0].clientY);
        }});
        scene.addEventListener('mouseleave', () => {{
            card.style.transform = 'rotateY(0deg) rotateX(0deg)';
        }});

        const layer = document.getElementById('hearts-layer');
        const symbols = ['💖', '💗', '🫂', '✨', '💕'];
        const total = {26 if st.session_state.love_live else 10};
        for (let i = 0; i < total; i++) {{
            const el = document.createElement('div');
            el.textContent = symbols[i % symbols.length];
            el.style.position = 'absolute';
            el.style.left = (Math.random() * 94) + '%';
            el.style.fontSize = (18 + Math.random() * 18) + 'px';
            el.style.animation = `floatHeart ${{4.5 + Math.random() * 4.5}}s linear ${{Math.random() * 3}}s infinite`;
            layer.appendChild(el);
        }}
    </script>
    """,
    height=430,
)

if st.button("💌 Baccha yahaa click krna", use_container_width=True):
    st.session_state.love_live = not st.session_state.love_live
    st.rerun()

st.write("")

m1, m2 = st.columns(2)
m1.metric("Forgive Counter 💖", st.session_state.forgive_count)
m2.metric("Hug Counter 🫂", st.session_state.hug_count)

b1, b2 = st.columns(2)
with b1:
    if st.button("🎁 betuu aapke liye ek surprise hai", use_container_width=True):
        st.session_state.forgive_count += 1
        st.session_state.show_surprise = True
        st.session_state.love_live = True
        if theme_name == "Playful":
            st.balloons()
        else:
            st.snow()
with b2:
    if st.button("🫂 ek baat kehni betaa aapko", use_container_width=True):
        st.session_state.hug_count += 1
        st.session_state.show_promise = True

if st.session_state.show_surprise:
    st.markdown(
        '<div class="note-box">🎁 <strong>Surprise:</strong> Happy New Year 2027 Mera Baccha! Aapke liye dil se I Love You 💖✨</div>',
        unsafe_allow_html=True,
    )

if st.session_state.show_promise:
    st.markdown(
        '<div class="note-box">🫂 me sab thik kar dunga mera baccha, bharosa rakhna. Aapka Betaa aapko is saal bahut kuch krke dikhayega.</div>',
        unsafe_allow_html=True,
    )
