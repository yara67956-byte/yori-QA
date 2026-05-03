import streamlit as st

st.set_page_config(page_title="Yara QA System", layout="wide")

# ---------------- STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: #ffffff;
}

.block-container {
    max-width: 1150px;
    margin: auto;
    padding-top: 40px;
}

.main-title {
    color: #E6003C !important;
    font-size: 64px;
    font-weight: 900;
    text-align: center;
    margin-bottom: 20px;
}

.sub-title {
    color: #111111 !important;
    font-size: 34px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 30px;
}

.slide {
    background: #ffffff;
    padding: 45px;
    border-radius: 30px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.10);
    min-height: 420px;
    border: 1px solid #eeeeee;
}

h1, h2, h3, h4, h5, h6 {
    color: #E6003C !important;
}

p, label, span, div {
    color: #111111 !important;
}

.stButton > button {
    background: #E6003C !important;
    color: white !important;
    border-radius: 18px !important;
    padding: 18px 35px !important;
    font-size: 22px !important;
    font-weight: 900 !important;
    border: none !important;
    width: 100% !important;
    height: 80px !important;
}

.stButton > button:hover {
    transform: scale(1.02);
    box-shadow: 0 8px 22px rgba(230,0,60,0.25);
}

.stProgress > div > div > div > div {
    background-color: #E6003C;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "mode" not in st.session_state:
    st.session_state.mode = "home"

if "slide" not in st.session_state:
    st.session_state.slide = 0

if "carA_refs" not in st.session_state:
    st.session_state.carA_refs = {
        "sanding": [],
        "surface": None,
        "primer": None,
        "painting": None
    }

if "carA_dims" not in st.session_state:
    st.session_state.carA_dims = {
        "co2": None,
        "vc": None,
        "t53": None
    }

# ---------------- SLIDES ----------------
slides = [
    "Start",
    "Dimensions Check",
    "Sanding",
    "Surface Preparation",
    "Primer",
    "Painting",
    "Component Weight Check",
    "Regulation File"
]

# ---------------- HOME PAGE ----------------
if st.session_state.mode == "home":
    st.markdown('<div class="main-title">Yori QA System</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Car A Quality Assurance</div>', unsafe_allow_html=True)

    st.markdown('<div class="slide">', unsafe_allow_html=True)
    st.write("Start with Car A. Car A will be the reference car. After finishing Car A, you can start Car B using the same steps with Car A images and measurements as reference.")

    if st.button("Start Car A QA"):
        st.session_state.mode = "carA"
        st.session_state.slide = 0
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

# ---------------- HEADER ----------------
current = slides[st.session_state.slide]
mode_title = "Car A QA" if st.session_state.mode == "carA" else "Car B QA"

st.markdown(f'<div class="main-title">{mode_title}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sub-title">{current}</div>', unsafe_allow_html=True)

st.progress((st.session_state.slide + 1) / len(slides))

st.markdown('<div class="slide">', unsafe_allow_html=True)

# ---------------- START ----------------
if current == "Start":
    st.header("Process Overview")

    if st.session_state.mode == "carA":
        st.write("This is the reference QA process. Upload and record Car A information first.")
    else:
        st.write("This is the Car B process. Repeat the same steps and compare with Car A references.")

# ---------------- DIMENSIONS CHECK ----------------
elif current == "Dimensions Check":
    st.header("Dimensions Check - After CNC machining ")

    if st.session_state.mode == "carA":
        st.subheader("Enter Car A Dimensions ")

        co2 = st.number_input("CO2 Thickness (min: 3mm)", key="carA_co2")
        vc = st.number_input("VC Width (min: 55mm)", key="carA_vc")
        t53 = st.number_input("T5.3 Depth Min: 45.0mm / Max: 58.0mm", key="carA_t53")

        st.checkbox("Matches CAD", key="carA_matches_cad")

        if st.button("Save Car A Dimensions"):
            st.session_state.carA_dims["co2"] = co2
            st.session_state.carA_dims["vc"] = vc
            st.session_state.carA_dims["t53"] = t53
            st.success("Car A dimensions saved as reference.")

    else:
        st.subheader("Enter Car B Dimensions")

        co2_b = st.number_input("Car B CO2 Thickness", key="carB_co2")
        vc_b = st.number_input("Car B VC Width", key="carB_vc")
        t53_b = st.number_input("Car B T5.3 Depth", key="carB_t53")

        st.subheader("Car A Reference Dimensions")

        if st.session_state.carA_dims["co2"] is not None:
            st.write(f"Car A CO2 Thickness: {st.session_state.carA_dims['co2']} mm")
            st.write(f"Car A VC Width: {st.session_state.carA_dims['vc']} mm")
            st.write(f"Car A T5.3 Depth: {st.session_state.carA_dims['t53']} mm")

            st.subheader("Comparison")
            st.write(f"CO2 Difference: {co2_b - st.session_state.carA_dims['co2']:.2f} mm")
            st.write(f"VC Difference: {vc_b - st.session_state.carA_dims['vc']:.2f} mm")
            st.write(f"T5.3 Difference: {t53_b - st.session_state.carA_dims['t53']:.2f} mm")

            st.checkbox("Car B dimensions match Car A reference")
        else:
            st.warning("No Car A dimensions saved yet.")

# ---------------- SANDING ----------------
elif current == "Sanding":
    st.header("Sanding Process")
    st.write("800 / 1200 / 3000")

    before = st.number_input("Weight Before Sanding")
    after = st.number_input("Weight After Sanding")

    if before > 0 and after > 0:
        st.metric("Removed Weight", f"{before - after:.2f} g")

    if st.session_state.mode == "carA":
        st.subheader("Upload 4 Sanding Reference Images")

        img1 = st.file_uploader("Sanding Image 1", type=["png", "jpg", "jpeg"], key="a_sand1")
        img2 = st.file_uploader("Sanding Image 2", type=["png", "jpg", "jpeg"], key="a_sand2")
        img3 = st.file_uploader("Sanding Image 3", type=["png", "jpg", "jpeg"], key="a_sand3")
        img4 = st.file_uploader("Sanding Image 4", type=["png", "jpg", "jpeg"], key="a_sand4")

        uploaded_images = [img1, img2, img3, img4]

        saved_images = []
        for img in uploaded_images:
            if img:
                saved_images.append(img.getvalue())

        if saved_images:
            st.session_state.carA_refs["sanding"] = saved_images

        cols = st.columns(2)
        for i, img_bytes in enumerate(st.session_state.carA_refs["sanding"]):
            with cols[i % 2]:
                st.image(img_bytes, caption=f"Sanding Reference {i + 1}", use_container_width=True)

    else:
        st.subheader("Car A Sanding Reference Images")
        st.info("Use these Car A uploaded photos as your guide while sanding Car B.")

        if st.session_state.carA_refs["sanding"]:
            cols = st.columns(2)
            for i, img_bytes in enumerate(st.session_state.carA_refs["sanding"]):
                with cols[i % 2]:
                    st.image(img_bytes, caption=f"Car A Reference {i + 1}", use_container_width=True)

            st.checkbox("Car B sanding matches Car A reference")
        else:
            st.warning("No Car A sanding images saved yet.")

# ---------------- SURFACE PREPARATION ----------------
elif current == "Surface Preparation":
    st.header("Surface Preparation")

    st.write("Apply tape on assembly areas.")
    st.checkbox("Tape Applied")

    st.subheader("Filler")
    st.write("Equipment: Silicone brush, filler, hardener, water")
    st.write("After drying: sand with 3000 sponge until glossy.")
    st.checkbox("FIller applied")


    if st.session_state.mode == "carA":
        uploaded = st.file_uploader("Upload Surface Image", type=["png", "jpg", "jpeg"], key="surface_img")

        if uploaded:
            st.session_state.carA_refs["surface"] = uploaded.getvalue()

        if st.session_state.carA_refs["surface"]:
            st.image(st.session_state.carA_refs["surface"], caption="Car A Surface Reference", use_container_width=True)

    else:
        st.subheader("Car A Surface Reference")
        st.info("Use this Car A surface photo as your guide while preparing Car B.")

        if st.session_state.carA_refs["surface"]:
            st.image(st.session_state.carA_refs["surface"], caption="Car A Surface Reference", use_container_width=True)
            st.checkbox("Car B surface preparation matches Car A reference")
        else:
            st.warning("No Car A surface image saved yet.")

# ---------------- PRIMER ----------------
elif current == "Primer":
    st.header("Primer")

    st.number_input("Weight After Primer")
    st.checkbox("Primer Applied")

    if st.session_state.mode == "carA":
        uploaded = st.file_uploader("Upload Primer Image", type=["png", "jpg", "jpeg"], key="primer_img")

        if uploaded:
            st.session_state.carA_refs["primer"] = uploaded.getvalue()

        if st.session_state.carA_refs["primer"]:
            st.image(st.session_state.carA_refs["primer"], caption="Car A Primer Reference", use_container_width=True)

    else:
        st.subheader("Car A Primer Reference")
        st.info("Use this Car A primer photo as your guide while applying primer to Car B.")

        if st.session_state.carA_refs["primer"]:
            st.image(st.session_state.carA_refs["primer"], caption="Car A Primer Reference", use_container_width=True)
            st.checkbox("Car B primer matches Car A reference")
        else:
            st.warning("No Car A primer image saved yet.")

# ---------------- PAINTING ----------------
elif current == "Painting":
    st.header("Painting")


    st.number_input("Weight After Painting")
    st.checkbox("Paint Applied")


    if st.session_state.mode == "carA":
        uploaded = st.file_uploader("Upload Painting Image", type=["png", "jpg", "jpeg"], key="painting_img")

        if uploaded:
            st.session_state.carA_refs["painting"] = uploaded.getvalue()

        if st.session_state.carA_refs["painting"]:
            st.image(st.session_state.carA_refs["painting"], caption="Car A Painting Reference", use_container_width=True)

    else:
        st.subheader("Car A Painting Reference")
        st.info("Use this Car A painting photo as your guide while painting Car B.")

        if st.session_state.carA_refs["painting"]:
            st.image(st.session_state.carA_refs["painting"], caption="Car A Painting Reference", use_container_width=True)
            st.checkbox("Car B painting matches Car A reference")
        else:
            st.warning("No Car A painting image saved yet.")

# ---------------- COMPONENT WEIGHT CHECK ----------------
elif current == "Component Weight Check":
    st.header("Over All Weight Check Before Assembly")

    body_weight = st.number_input("Car Body Weight (g)", min_value=0.0)
    wheels_weight = st.number_input("4 Wheels Weight (g)", min_value=0.0)
    axles_weight = st.number_input("Axles Weight (g)", min_value=0.0)
    front_wing = st.number_input("Front Wing Weight (g)", min_value=0.0)
    rear_wing = st.number_input("Rear Wing Weight (g)", min_value=0.0)
    halo = st.number_input("Halo (g)", min_value=0.0)
    helmet = st.number_input("Helmet (g)", min_value=0.0)


    total_weight = body_weight + wheels_weight + axles_weight + front_wing + rear_wing + halo + helmet

    st.metric("Total Weight", f"{total_weight:.2f} g")

    if total_weight > 0:
        if total_weight < 48:
            st.error(f"Underweight by {48 - total_weight:.2f} g")
        elif total_weight > 49:
            st.error(f"Overweight by {total_weight - 49:.2f} g")
        else:
            st.success("Within 48–49 g limit")

    st.checkbox("All components and weight have been checked")

# ---------------- REGULATION FILE ----------------
elif current == "Regulation File":
    st.header("Regulation File")

    pdf_url = "https://drive.google.com/file/d/1lBlMZvSIRSAXkw9vHTBJVE3g9Sx3XWHB/view?usp=sharing"

    st.markdown(
        f"""
        <iframe 
            src="{pdf_url}" 
            width="100%" 
            height="650px"
            style="border: 2px solid #E6003C; border-radius: 15px;">
        </iframe>
        """,
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- NAVIGATION ----------------
st.divider()

col1, col2 = st.columns(2)

with col1:
    if st.session_state.slide > 0:
        if st.button("Back"):
            st.session_state.slide -= 1
            st.rerun()

with col2:
    if st.session_state.slide < len(slides) - 1:
        if st.button("Next"):
            st.session_state.slide += 1
            st.rerun()
    else:
        if st.session_state.mode == "carA":
            if st.button("Start Car B QA"):
                st.session_state.mode = "carB"
                st.session_state.slide = 0
                st.rerun()
        else:
            st.success("QA Complete")
