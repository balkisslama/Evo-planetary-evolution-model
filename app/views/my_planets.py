# My planets: every planet the user saved, kept in data/users.db so it survives a restart
import streamlit as st
from style import apply_style, TAG_OPEN, TAG_CLOSE
from topbar import show_topbar
from result_card import STAGES, LIQUIDS, NEED_LABELS, RESULT_CSS, need_text, star_type
from planet_store import list_planets, delete_planet

apply_style("space.jpg")
show_topbar()

MINE_CSS = """
.mine-title { font-family: 'Orbitron', sans-serif; font-size: 2.4rem; font-weight: 900; margin-top: -1rem; }
.mine-intro { color: #c5d2e0; font-size: 1.05rem; line-height: 1.6; margin-bottom: 1rem; }
.p-name { font-family: 'Orbitron', sans-serif; font-size: 1.35rem; font-weight: 700; color: #ffffff; letter-spacing: 0.05rem; }
.p-date { color: #9fb3c8; font-size: 0.8rem; }
.p-label { color: #9fb3c8; font-size: 0.75rem; letter-spacing: 0.05rem; text-transform: uppercase; }
.p-value { color: #ffffff; font-size: 1.05rem; font-weight: 600; }
.p-life { color: #ff9f43; font-size: 1.05rem; font-weight: 700; }
.album-empty { border: 1px dashed rgba(255,255,255,0.3); border-radius: 14px; padding: 1rem;
               color: #c5d2e0; text-align: center; line-height: 1.6; }
"""
st.markdown(TAG_OPEN + MINE_CSS + RESULT_CSS + TAG_CLOSE, unsafe_allow_html=True)

# ---------- title + guide ----------
t_left, t_right = st.columns([3, 1], vertical_alignment="center")
with t_left:
    st.markdown('<div class="mine-title">MY PLANETS</div>', unsafe_allow_html=True)
with t_right:
    if st.button("🔭 Build a new planet", use_container_width=True, key="mine_build"):
        st.switch_page("views/build.py")

st.markdown(
    '<div class="mine-intro">Every planet you saved with <b>➕ Add to My planets</b> lives here. '
    "They are stored on your account, so they are still here after you log out or restart the app.</div>",
    unsafe_allow_html=True,
)
with st.expander("📖 What do the words on this page mean?"):
    st.markdown(
        """
- **Star type**: the family of star your planet circles. *M* = small red dwarf, *K* = orange star,
  *G* = a star like our Sun, *F or hotter* = big bright star that burns out fast.
- **Distance from its star (AU)**: 1 AU is Earth's distance from the Sun (150 million km).
  Example: 0.5 AU = half as far as Earth, so much hotter.
- **Life stage (0 to 4)**: how far life could get on that planet.
  0 = no life, 1 = chemistry only, 2 = self-copying molecules, 3 = contained cells, 4 = evolving life (like early Earth).
- **Score (plausibility, 0 to 100)**: how strongly science supports that result. Early Earth scores 70.
- **🧬 Make it evolve**: watch life change over millions of years. Greyed out when the stage is 0, because nothing can evolve.
- **🖼️ Evolved life**: an album of the creatures your planet produced, with the conditions behind them.
  It fills up once you make a planet evolve (coming in the next steps).
- **🔍 Details**: the score of each of the 6 needs for life, and what holds life back.
"""
    )

planets = list_planets()

if not planets:
    st.info("You have no saved planets yet. Build one, press **➕ Add to My planets**, give it a name, and it appears here.")
    st.stop()

# ---------- quick summary ----------
alive = sum(1 for x in planets if int(x["result"].get("stage", 0)) >= 1)
best = max(planets, key=lambda x: float(x["result"].get("plausibility", 0)))
m1, m2, m3 = st.columns(3)
m1.metric("Saved planets", len(planets), help="How many planets you have saved on your account.")
m2.metric("Where life can start", alive,
          help="Planets that reach at least stage 1 (chemistry only). Only these can be made to evolve.")
m3.metric("Highest score", f"{float(best['result'].get('plausibility', 0)):.0f} / 100",
          help=f"Your planet with the best plausibility score: {best['name']}. Early Earth scores 70.")

st.markdown("&nbsp;", unsafe_allow_html=True)

# ---------- one card per planet ----------
for item in planets:
    pid, p, r = item["id"], item["planet"], item["result"]
    stage = int(r.get("stage", 0))
    stage_name, stage_help = STAGES.get(stage, ("Unknown", ""))
    plaus = float(r.get("plausibility", 0))
    star_name, star_help = star_type(p.get("star_temp", 5778))
    life_class = "p-life" if stage == 4 else "p-value"   # orange = the highlight: real evolving life

    with st.container(border=True):
        c_name, c_star, c_dist, c_stage, c_score = st.columns([2.2, 1.4, 1.2, 1.8, 1])
        c_name.markdown(f'<div class="p-name">🪐 {item["name"]}</div>'
                        f'<div class="p-date">Saved {item["saved_at"]}</div>', unsafe_allow_html=True)
        c_star.markdown(f'<div class="p-label">Star type</div><div class="p-value">{star_name}</div>',
                        unsafe_allow_html=True, help=star_help)
        c_dist.markdown(f'<div class="p-label">From its star</div>'
                        f'<div class="p-value">{float(p.get("orbit_distance", 1)):.2f} AU</div>',
                        unsafe_allow_html=True, help="1 AU = Earth's distance from the Sun (150 million km).")
        c_stage.markdown(f'<div class="p-label">Life stage</div><div class="{life_class}">{stage}. {stage_name}</div>',
                         unsafe_allow_html=True, help=stage_help)
        c_score.markdown(f'<div class="p-label">Score</div><div class="p-value">{plaus:.0f} / 100</div>',
                         unsafe_allow_html=True, help="How strongly science supports this result. Early Earth scores 70.")

        b1, b2, b3, b4 = st.columns(4)
        can_evolve = stage >= 1
        if b1.button("🧬 Make it evolve", key=f"evolve_{pid}", use_container_width=True, disabled=not can_evolve,
                     help="Watch life change over millions of years. Only possible from stage 1 upwards."
                     if can_evolve else "Greyed out: no life can start here (stage 0), so there is nothing to evolve."):
            st.session_state["evolve_planet"] = item
            st.info("The evolution page is coming in step 10. Your planet is ready for it.")
        album_key, details_key, delete_key = f"album_{pid}", f"details_{pid}", f"confirm_del_{pid}"
        if b2.button("🖼️ Evolved life", key=f"album_btn_{pid}", use_container_width=True,
                     help="The album of creatures this planet produced, with their conditions."):
            st.session_state[album_key] = not st.session_state.get(album_key, False)
        if b3.button("🔍 Details", key=f"details_btn_{pid}", use_container_width=True,
                     help="See the score of each of the 6 needs for life."):
            st.session_state[details_key] = not st.session_state.get(details_key, False)
        if b4.button("🗑️ Delete", key=f"delete_btn_{pid}", use_container_width=True,
                     help="Remove this planet from your list. You will be asked to confirm."):
            st.session_state[delete_key] = True

        # are you sure? (deleting can't be undone)
        if st.session_state.get(delete_key):
            st.warning(f"Delete **{item['name']}** for good? This can't be undone.")
            d1, d2 = st.columns(2)
            if d1.button("Yes, delete it", key=f"yes_del_{pid}", use_container_width=True):
                delete_planet(pid)
                st.session_state.pop(delete_key, None)
                st.rerun()
            if d2.button("No, keep it", key=f"no_del_{pid}", use_container_width=True):
                st.session_state.pop(delete_key, None)
                st.rerun()

        # album of evolved life (placeholder until steps 9 to 11)
        if st.session_state.get(album_key):
            if can_evolve:
                st.markdown(
                    '<div class="album-empty">🖼️ <b>No evolved life yet.</b><br>'
                    "Press <b>🧬 Make it evolve</b> (coming in step 10). Each time, Evo will add a picture of the creature "
                    "it imagines, plus the conditions that shaped it (years passed, oxygen, temperature...). "
                    "The pictures are artistic impressions, not real photos.</div>",
                    unsafe_allow_html=True,
                )
            else:
                st.markdown('<div class="album-empty">🖼️ This planet is at stage 0, so no life can start and the album '
                            "will stay empty. Try building a planet with liquid and a mild temperature.</div>",
                            unsafe_allow_html=True)

        # details: the 6 needs
        if st.session_state.get(details_key):
            liquid = str(r.get("liquid", p.get("liquid_type", "none")))
            st.markdown(f"**Liquid used:** {LIQUIDS.get(liquid, liquid)}")
            st.markdown(f"**What holds life back:** {need_text(r.get('limiting_factor', ''))}")
            if "scores" in r:
                st.caption("Each need scores from 0 (missing) to 1 (perfect). A need passes at 0.5. "
                           "The lowest one is the weakest link and decides the result.")
                for name, label in NEED_LABELS.items():
                    score = float(r["scores"].get(name, 0))
                    mark = "✅" if score >= 0.5 else "❌"
                    st.progress(min(max(score, 0.0), 1.0), text=f"{mark} {label}: {score:.2f}")
