import streamlit as st
import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder
def identity_tokenizer(text):
    return text

diagnosis_model = joblib.load('desesis.pkl')
hospital_model = joblib.load('hospital_predictor.pkl')
label_encoders = joblib.load('label_encoders.pkl')
hospital_encoder = joblib.load('hospital_encoder.pkl')

input_ranges = {
    'systolic_bp': (70, 200),
    'diastolic_bp': (40, 150),
    'temperature': (35.0, 42.0),
    'sugar_level': (50, 300)
}

st.title('نظام التوصية بالمستشفيات 🏥')
st.markdown("""
**أدخل بيانات المريض للحصول على التشخيص والمركز الطبي المقترح**
""")


with st.form("patient_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("البيانات السريرية")
        systolic = st.slider(
            "ضغط الدم (انقباضي)", 
            min_value=input_ranges['systolic_bp'][0], 
            max_value=input_ranges['systolic_bp'][1],
            value=120
        )
        diastolic = st.slider(
            "ضغط الدم (انبساطي)", 
            min_value=input_ranges['diastolic_bp'][0], 
            max_value=input_ranges['diastolic_bp'][1],
            value=80
        )
        temperature = st.slider(
            "درجة الحرارة (°C)", 
            min_value=input_ranges['temperature'][0], 
            max_value=input_ranges['temperature'][1],
            value=37.0,
            step=0.1
        )
        sugar = st.slider(
            "معدل السكر (mg/dL)", 
            min_value=input_ranges['sugar_level'][0], 
            max_value=input_ranges['sugar_level'][1],
            value=100
        )
    
    with col2:
        st.subheader("الأعراض والموقع")
        symptoms = st.multiselect(
            "الأعراض",
            options=[
                "ألم في الصدر", "خفقان", "ضيق تنفس", 
                "حمى", "قشعريرة", "غثيان", 
                "كدمات", "نزيف", "آلام حادة",
                "تورم في الأطراف", "تعب شديد", "إسهال"
            ]
        )
        city = st.selectbox(
            "المدينة",
            options=["جدة", "رابغ", "ثول", "ذهبان"]
        )
    
    submitted = st.form_submit_button("توصية المستشفى")

if submitted:
    try:
        diagnosis_input = pd.DataFrame({
            'ضغط الدم (انقباضي)': [systolic],
            'ضغط الدم (انبساطي)': [diastolic],
            'درجة الحرارة': [temperature],
            'معدل السكر': [sugar],
            'الأعراض': [symptoms]
        })
        diagnosis = diagnosis_model.predict(diagnosis_input)[0]
        
        diagnosis_encoded = label_encoders['التشخيص المحتمل'].transform([diagnosis])
        city_encoded = label_encoders['المدينة'].transform([city])
        hospital_encoded = hospital_model.predict([[diagnosis_encoded[0], city_encoded[0]]])
        hospital = hospital_encoder.inverse_transform(hospital_encoded)[0]
        
        st.success(f"### التشخيص المحتمل: {diagnosis}")
        st.success(f"### المستشفى المقترح: {hospital}")
        
    except Exception as e:
        st.error(f"حدث خطأ: {str(e)}")

st.sidebar.markdown("""
### نطاقات المدخلات الطبيعية:
- **ضغط الدم الانقباضي**: 90-120 mmHg
- **ضغط الدم الانبساطي**: 60-80 mmHg
- **درجة الحرارة**: 36.5-37.5°C
- **سكر الدم الصائم**: 70-100 mg/dL
""")