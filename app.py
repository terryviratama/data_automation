import streamlit as st
import pandas as pd
import plotly.express as px

# --- page setup ---

st.set_page_config(
    page_title = "Data Auto",
    layout = "wide",
                   )
# --- app title ---
st.title(":material/Chart_Data: Data Automation App")
st.markdown("Upload your csv file to discover the world")

# --- file Uploader ---
upload_file = st.file_uploader("Choose your CSV file", type="csv")

if upload_file :
    # load csv to data frame
    @st.cache_data
    def load_data(file):
        first_line = file.readline().decode("utf-8", errors = "ignore") #cek pemisah
        file.seek(0) 
        sep = ";" if first_line.count(";") > first_line.count(",") else ","

        return pd.read_csv(file,sep=sep,engine="pyarrow")

    df = load_data(upload_file)
    st.success("File uploaded successfully")

    #preview
    st.subheader(":material/Table_Chart: Data Preview")
    st.dataframe(df.head(6),use_container_width=True)
    st.subheader(":material/Table_Chart: Data Num Info")
    st.table(df.describe())

    #column selection
    all_col = df.columns.to_list()
    matrix_col = df.select_dtypes(include="number").columns.to_list()

    st.subheader("Chart Setting")
    chart_type = st.radio("Choose chart type:",["Bar Chart","Box"])

    x_axis = st.selectbox("Select x-axis (category):",all_col)
    y_axis = st.selectbox("Select y-axis (matrix):",matrix_col)

    # chart display
    if chart_type == "Bar Chart":
        st.subheader(":material/Bar_Chart: Bar Chart")
        fig = px.bar(df, x = x_axis, y = y_axis, color = x_axis )
        st.plotly_chart(fig, use_container_width = True)
    elif chart_type == "Box":
        st.subheader(":material/Waterfall_Chart: Box")
        fig = px.box(df, x = x_axis, y = y_axis, color = x_axis )
        st.plotly_chart(fig, use_container_width = True)
else:
    st.info("Upload your csv file to begin")







