import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

st.set_page_config(
    page_title="Anomaly Detection App",
    layout="wide"
)

st.title("Anomaly Detection System")
st.write("Upload a CSV file and detect unusual records using Isolation Forest.")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    numeric_columns = df.select_dtypes(include=np.number).columns.tolist()

    selected_columns = st.multiselect(
        "Select numerical columns for anomaly detection",
        numeric_columns,
        default=numeric_columns
    )

    contamination = st.slider(
        "Expected percentage of anomalies",
        min_value=0.01,
        max_value=0.20,
        value=0.05,
        step=0.01
    )

    if st.button("Detect Anomalies"):
        if len(selected_columns) == 0:
            st.error("Please select at least one numerical column.")
        else:
            data = df[selected_columns]

            data = data.fillna(data.mean())

            scaler = StandardScaler()
            scaled_data = scaler.fit_transform(data)

            model = IsolationForest(
                contamination=contamination,
                random_state=42
            )

            predictions = model.fit_predict(scaled_data)

            df["Anomaly"] = predictions
            df["Status"] = df["Anomaly"].map({
                1: "Normal",
                -1: "Anomaly"
            })

            anomaly_count = (df["Status"] == "Anomaly").sum()
            normal_count = (df["Status"] == "Normal").sum()

            st.subheader("Detection Summary")
            st.write("Normal Records:", normal_count)
            st.write("Anomaly Records:", anomaly_count)

            st.subheader("Detected Anomalies")
            st.dataframe(df[df["Status"] == "Anomaly"])

            if len(selected_columns) >= 2:
                st.subheader("Anomaly Visualization")

                fig, ax = plt.subplots()

                normal_data = df[df["Status"] == "Normal"]
                anomaly_data = df[df["Status"] == "Anomaly"]

                ax.scatter(
                    normal_data[selected_columns[0]],
                    normal_data[selected_columns[1]],
                    label="Normal"
                )

                ax.scatter(
                    anomaly_data[selected_columns[0]],
                    anomaly_data[selected_columns[1]],
                    label="Anomaly"
                )

                ax.set_xlabel(selected_columns[0])
                ax.set_ylabel(selected_columns[1])
                ax.set_title("Normal vs Anomaly Records")
                ax.legend()

                st.pyplot(fig)

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Result CSV",
                data=csv,
                file_name="anomaly_detection_result.csv",
                mime="text/csv"
            )
else:
    st.info("Please upload a CSV file to start.")