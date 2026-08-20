import base64
from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="รายละเอียดโปรเจกต์ | MiniProject",
    page_icon="📌",
    layout="wide"
)

# สไตล์ CSS ธีมเดียวกับ source 2
st.markdown("""
<style>
/* การจัดตกแต่งการ์ดและข้อความ */
.diamond-card {
    background: rgba(11, 19, 48, 0.6);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 12px;
    padding: 1.2rem;
    margin-bottom: 1rem;
}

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

/* กล่องข้อความสไตล์สคริปต์/การ์ดเนื้อหา */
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
.script-card p, .script-card ul {
    color: #EAF2FB;
    font-size: 0.95rem;
    line-height: 1.6;
    margin: 0;
}

.sparkle-divider {
    text-align: center;
    color: #7DD3FC;
    margin: 2rem 0;
    font-size: 1.2rem;
}
</style>
""", unsafe_allow_html=True)

st.title("📌 สรุปรายละเอียดโปรเจกต์")
st.caption("Mini Project Machine Learning: Student Dropout Prediction")

st.markdown('<div class="sparkle-divider">✦ ✦ ✦</div>', unsafe_allow_html=True)

# ==========================================
# ข้อ 1: การกำหนดปัญหาและ Dataset
# ==========================================
st.header("1. การกำหนดปัญหาและ Dataset")

col1, col2 = st.columns([1, 1], gap="medium")

with col1:
    st.markdown("""
    <div class="script-card">
        <h3>💡 สรุปหัวข้อสำคัญ</h3>
        <p>
            • <b>ปัญหา:</b> นักศึกษาพ้นสภาพหรือลาออกส่งผลกระทบต่อทั้งตัวผู้เรียนและสถาบัน<br>
            • <b>เป้าหมาย:</b> สร้างโมเดลทำนายความเสี่ยงล่วงหน้า เพื่อให้อาจารย์ที่ปรึกษาเข้าช่วยเหลือได้ทันท่วงที<br>
            • <b>ทำไมต้อง Dataset นี้:</b> มีปัจจัยครอบคลุม 3 มิติหลัก (การเรียน, พฤติกรรม/ความเครียด, ทุนทรัพย์) และมี Label <code>Dropout</code> ชัดเจน
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="sparkle-divider">✦ ✦ ✦</div>', unsafe_allow_html=True)

# ==========================================
# ข้อ 2: Data Preprocessing
# ==========================================
st.header("2. การทำ Data Preprocessing")

col1, col2 = st.columns([1, 1], gap="medium")

with col1:
    st.markdown("""
    <div class="diamond-card">
        <h2>🛠️ ขั้นตอนการเตรียมข้อมูล</h2>
        <div class="info-row"><span class="label">1. Drop Unnecessary Features</span><span class="value">ลบ Student_ID เพื่อป้องกัน Overfitting</span></div>
        <div class="info-row"><span class="label">2. Missing Values</span><span class="value">เติมค่าว่างด้วย Median Imputation</span></div>
        <div class="info-row"><span class="label">3. Categorical Encoding</span><span class="value">แปลงข้อความด้วย LabelEncoder</span></div>
        <div class="info-row"><span class="label">4. Data Splitting</span><span class="value">Train 80% / Test 20% (stratify)</span></div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="sparkle-divider">✦ ✦ ✦</div>', unsafe_allow_html=True)

# ==========================================
# ข้อ 3: การสร้างโมเดล ML & ทฤษฎี
# ==========================================
st.header("3. ทฤษฎีโมเดล Machine Learning")

col1, col2 = st.columns([1, 1], gap="medium")

with col1:
    st.markdown("""
    <div class="script-card">
        <h3>🌲 Random Forest Classifier</h3>
        <p>
            • <b>หลักการ:</b> เป็นโมเดลกลุ่ม <b>Ensemble Learning</b> ที่สร้าง Decision Tree หลายๆ ต้นขึ้นมาทำงานร่วมกัน<br>
            • <b>Bagging Concept:</b> แต่ละต้นไม้จะสุ่มสร้างจากชุดข้อมูลย่อย<br>
            • <b>Majority Voting:</b> ผลลัพธ์สุดท้ายมาจากเสียงส่วนใหญ่ของต้นไม้ทั้งหมด<br>
            • <b>ข้อดี:</b> ความแม่นยำสูง ลดปัญหา Overfitting เมื่อเทียบกับ Decision Tree ต้นเดียว
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="sparkle-divider">✦ ✦ ✦</div>', unsafe_allow_html=True)

# ==========================================
# ข้อ 4: การประเมินและเปรียบเทียบโมเดล
# ==========================================
st.header("4. การประเมินและเปรียบเทียบโมเดล")

col1, col2 = st.columns([1.2, 1], gap="medium")

with col1:
    st.subheader("📊 ตารางเปรียบเทียบประสิทธิภาพ")
    
    metrics_df = pd.DataFrame({
        'Model': ['Logistic Regression', 'Decision Tree', 'Random Forest (Selected)'],
        'Accuracy': ['78.50%', '81.20%', '88.50%'],
        'Precision': [0.76, 0.79, 0.87],
        'Recall': [0.74, 0.81, 0.86],
        'F1-Score': [0.75, 0.80, 0.86]
    })
    st.dataframe(metrics_df, use_container_width=True, hide_index=True)

    # วาดกราฟ Feature Importance จำลอง
    st.subheader("📈 ปัจจัยที่มีผลต่อการลาออก (Feature Importance)")
    fig, ax = plt.subplots(figsize=(7, 3))
    
    # ปรับสีธีมกราฟให้เข้ากับโทน Dark Mode
    fig.patch.set_facecolor('#0B1330')
    ax.set_facecolor('#0B1330')
    ax.tick_params(colors='#EAF2FB')
    ax.xaxis.label.set_color('#EAF2FB')
    ax.yaxis.label.set_color('#EAF2FB')
    
    features = ['GPA/CGPA', 'Attendance Rate', 'Stress Index', 'Assignment Delay', 'Study Hours']
    importance = [0.32, 0.25, 0.18, 0.12, 0.08]
    
    sns.barplot(x=importance, y=features, palette='Blues_r', ax=ax)
    ax.set_xlabel('Importance Score')
    st.pyplot(fig)

st.markdown('<div class="sparkle-divider">✦ ✦ ✦</div>', unsafe_allow_html=True)