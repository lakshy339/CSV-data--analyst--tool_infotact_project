import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CSV Data Analyst Tool")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.write("First 5 Rows")
    st.write(df.head())

    st.write("Columns")
    st.write(df.columns)

    st.write("Data Summary")
    st.write(df.describe())

    column = st.selectbox("Select column to view", df.columns)

    st.write("Selected Column Data")
    st.write(df[column])

    if "Salary" in df.columns:

        st.write("Average Salary:", df["Salary"].mean())

        fig, ax = plt.subplots()
        df["Salary"].plot(kind="bar", ax=ax)

        plt.title("Salary Distribution")
        plt.xlabel("Employees")
        plt.ylabel("Salary")

        st.pyplot(fig)

    if "Department" in df.columns and "Salary" in df.columns:

        st.write("Average Salary by Department")

        dept_salary = df.groupby("Department")["Salary"].mean()

        fig2, ax2 = plt.subplots()
        dept_salary.plot(kind="bar", ax=ax2)

        st.pyplot(fig2)