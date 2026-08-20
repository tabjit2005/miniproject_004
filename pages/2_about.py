import base64
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Project Overview & Presentation", page_icon="📌", layout="wide")


page_setup(
    page_title="ผู้พัฒนา | MiniProject",
    page_icon="🧑‍💻",
    hero_title="🧑‍💻 ผู้พัฒนาโปรเจกต์",
    hero_subtitle="ข้อมูลผู้จัดทำ MiniProject Machine Learning",
)

# สไตล์ CSS ธีมเดียวกับ project_detail.py
st.markdown("""
<style>
/* รูปโปรไฟล์แบบวงกลมพร้อมแสง Border */
.profile-photo-wrap {
    display: flex;
    justify-content: center;
    margin-bottom: 1.4rem;
}
.profile-photo-wrap img {
    width: 180px;
    height: 180px;
    border-radius: 50%;
    border: 3px solid transparent;
    background:
        linear-gradient(#0B1330, #0B1330) padding-box,
        linear-gradient(135deg, #7DD3FC, #38BDF8, #D4AF37) border-box;
    box-shadow: 0 0 30px rgba(56, 189, 248, 0.25);
    object-fit: cover;
}

/* การจัดตกแต่งการ์ดและข้อความ */
.diamond-card h2 {
    color: #EAF2FB;
    font-weight: 700;
    font-size: 1.3rem;
    margin: 0 0 1rem 0;
}

.info-row {
    display: flex;
    justify-content: space-between;
    padding: 10px 4px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    font-size: 0.95rem;
}
.info-row:first-of-type { border-top: none; }
.info-row span.label { color: #9FB4CE; }
.info-row span.value { font-weight: 600; color: #7DD3FC; }

/* กล่องข้อความ/คำแนะนำสไตล์สคริปต์ */
.script-card {
    background: rgba(11, 19, 48, 0.6);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-left: 4px solid #38BDF8;
    border-radius: 12px;
    padding: 1.2rem;
    height: 100%;
}
.script-card h3 {
    color: #7DD3FC;
    font-size: 1.05rem;
    font-weight: 700;
    margin: 0 0 0.6rem 0;
}
.script-card p {
    color: #EAF2FB;
    font-size: 0.95rem;
    line-height: 1.6;
    margin: 0;
}
</style>
""", unsafe_allow_html=True)

# โหลดรูปภาพโปรไฟล์
photo_b64 = ""
photo_path = Path(__file__).resolve().parent.parent / "assets" / "2.jpg"
if photo_path.exists():
    photo_b64 = base64.b64encode(photo_path.read_bytes()).decode()

# แสดงผลแบบ 2 คอลัมน์สไตล์เดียวกับ project_detail
col1, col2 = st.columns([1, 1], gap="medium")

with col1:
    # แสดงรูปภาพโปรไฟล์กรณีมีไฟล์ภาพ
    if photo_b64:
        st.markdown(
            f'<div class="profile-photo-wrap"><img src="data:image/jpeg;base64,{photo_b64}"></div>',
            unsafe_allow_html=True,
        )
    
    st.markdown(
        """
        <div class="diamond-card">
            <h2>👤 ข้อมูลผู้จัดทำ</h2>
            <div class="info-row"><span class="label">ชื่อ-นามสกุล</span><span class="value">กมลวรรณ ทับจิต</span></div>
            <div class="info-row"><span class="label">รหัสนักศึกษา</span><span class="value">664245002</span></div>
            <div class="info-row"><span class="label">หมู่เรียน</span><span class="value">Sec. 66/43</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="script-card">
            <h3>🎓 ข้อมูลวิชาและสถาบัน</h3>
            <p>
                <b>รายวิชา:</b> Mini Project Machine Learning<br>
                <b>วัตถุประสงค์:</b> เพื่อพัฒนา Web Application ในการทำนายความเสี่ยงการพ้นสภาพนักศึกษา โดยประยุกต์ใช้โมเดล Machine Learning ร่วมกับ Streamlit Framework
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    st.markdown(
        """
        <div class="diamond-card" style="margin-top: 1rem; border-color: #38BDF8;">
            <h2 style="color: #7DD3FC; font-size: 1.1rem; margin-bottom: 0.4rem;">💬 สคริปต์แนะนำตัว</h2>
            <p style="color: #EAF2FB; font-size: 0.95rem; margin: 0; line-height: 1.5;">
                "สวัสดีค่ะ ดิฉันนางสาวกมลวรรณ ทับจิต รหัสนักศึกษา 664245002 หมู่เรียน 66/43 ผู้พัฒนา Mini Project ระบบทำนายความเสี่ยงการลาออกของนักศึกษาค่ะ"
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<div class="sparkle-divider">✦ ✦ ✦</div>', unsafe_allow_html=True)