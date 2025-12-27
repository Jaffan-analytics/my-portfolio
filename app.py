import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Employee People Analytics Dashboard",
    layout="wide"
)

st.sidebar.header("Filter Analisis")

selected_factor = st.sidebar.selectbox(
    "Pilih Faktor",
    options=[
        'job_satisfaction',
        'wlb',
        'work_env',
        'workload',
        'stress',
        'career_growth',
        'salary'
    ]
)

st.sidebar.header("Tentang Dashboard")
st.sidebar.markdown(
    """
Dashboard ini saya buat didasari oleh hasil analisis saya tentang data **Employee Survey Data**
untuk memahami faktor dan alasan yang mempengaruhi kepuasan kerja karyawan.
    """
)

st.title("Employee People Analytics Dashboard")
st.divider()


@st.cache_data()
def load_data(): 
    return pd.read_csv("assignment_employee_survey.csv")

df = load_data()


st.subheader("Overview Dataset")
col1, col2, col3 = st.columns(3)

col1.metric("Total Karyawan", df.shape[0])
col2.metric("Total Kolom", df.shape[1])
col3.metric("Missing Values", int(df.isna().sum().sum()))

st.dataframe(df.head())


st.subheader(f"Distribusi {selected_factor.replace('_', ' ').title()}")

fig = px.histogram(
    df,
    x=selected_factor,
    nbins=10,
    title=f"Distribusi {selected_factor.replace('_', ' ').title()}"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader(f"Outlier Analysis: {selected_factor.replace('_', ' ').title()}")

fig_box = px.box(
    df,
    x=selected_factor,
    title=f"Boxplot {selected_factor.replace('_', ' ').title()}"
)

st.plotly_chart(fig_box, use_container_width=True)


st.subheader("Insight Singkat")

st.write(
    f"""
    Berdasarkan visualisasi di atas, 
    dapat dilihat bagaimana sebaran nilai {selected_factor.replace('_', ' ')} 
    di antara karyawan. Dari sini, dapat dikenali adanya potensi ketimpangan, 
    nilai yang sangat menyimpang (outlier), serta gambaran umum mengenai 
    tingkat kepuasan dan beban kerja mereka yang tentu nya berpengaruh pada kinerja karyawan.
    """

    f"""
    Dari hasil rata-rata dapat dilihat bahwa departement yang memiliki nilai job_satisfaction tertinggi
    adalah Sales. Lalu untuk job_level atau tingkatan posisi kerja yang tertinggi nilai job_satisfaction adalah Mid. 
    Dan untuk emp_type atau tipe karyawan yang tertinggi nilai job_satisfaction nya adalah Full-Time.
    """
)
