import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from model import predict_grade

st.set_page_config(page_title="Student Grade Predictor", layout="centered")

st.title("🎓 Student Performance Prediction System")
st.write("Predict final student grades using Machine Learning")

st.write("---")


# CSV UPLOAD PREDICTION

st.header("📂 Predict Using CSV File")

uploaded_file = st.file_uploader(
    "Upload a CSV file with students data",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Uploaded Students Data")
    st.dataframe(df)

    if st.button("Predict Grades for CSV"):
        predictions = []

        for _, row in df.iterrows():
            student_data = {
                "studytime": row.get("studytime", 2),
                "absences": row.get("absences", 0),
                "G1": row.get("G1", 0),
                "G2": row.get("G2", 0)
            }

            pred = predict_grade(student_data)
            predictions.append(pred)

        df["Predicted_G3"] = predictions
        
        # Store predictions in session state
        st.session_state.predicted_df = df

        st.success("✅ Predictions Completed")
        st.dataframe(df)

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download Predicted CSV",
            csv,
            "predicted_students.csv",
            "text/csv"
        )

    # Show progress chart button only if predictions exist
    if 'predicted_df' in st.session_state:
        st.write("---")
        if st.button("📊 Show Progress Charts"):
            st.subheader("📈 Student Progress Visualization")
            
            df_with_predictions = st.session_state.predicted_df
            
            # Create figure with multiple subplots
            num_students = len(df_with_predictions)
            
            if num_students <= 5:
                # Show individual charts for small datasets
                fig, axes = plt.subplots(num_students, 1, figsize=(10, 4 * num_students))
                
                if num_students == 1:
                    axes = [axes]
                
                for idx, (_, row) in enumerate(df_with_predictions.iterrows()):
                    grades = [row['G1'], row['G2'], row['Predicted_G3']]
                    periods = ['G1\n(Period 1)', 'G2\n(Period 2)', 'G3\n(Predicted)']
                    
                    axes[idx].plot(periods, grades, marker='o', linewidth=2, markersize=8, color='#2E86AB')
                    axes[idx].fill_between(range(len(periods)), grades, alpha=0.3, color='#2E86AB')
                    axes[idx].set_ylabel('Grade', fontsize=10)
                    axes[idx].set_title(f'Student {idx + 1} Progress', fontsize=12, fontweight='bold')
                    axes[idx].grid(True, alpha=0.3)
                    axes[idx].set_ylim(0, 105)
                    
                    # Add value labels
                    for i, (period, grade) in enumerate(zip(periods, grades)):
                        axes[idx].text(i, grade + 2, f'{grade:.1f}', ha='center', fontsize=9)
                
                plt.tight_layout()
                st.pyplot(fig)
            else:
                # Show combined chart for larger datasets
                fig, ax = plt.subplots(figsize=(12, 6))
                
                for idx, (_, row) in enumerate(df_with_predictions.iterrows()):
                    grades = [row['G1'], row['G2'], row['Predicted_G3']]
                    periods = ['G1', 'G2', 'G3 (Predicted)']
                    ax.plot(periods, grades, marker='o', linewidth=1.5, markersize=6, 
                           alpha=0.7, label=f'Student {idx + 1}')
                
                ax.set_xlabel('Grading Period', fontsize=12)
                ax.set_ylabel('Grade', fontsize=12)
                ax.set_title('All Students Grade Progress', fontsize=14, fontweight='bold')
                ax.grid(True, alpha=0.3)
                ax.set_ylim(0, 105)
                ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)
                
                plt.tight_layout()
                st.pyplot(fig)
            
            # Show statistics
            st.subheader("📊 Overall Statistics")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Average G1", f"{df_with_predictions['G1'].mean():.2f}")
            with col2:
                st.metric("Average G2", f"{df_with_predictions['G2'].mean():.2f}")
            with col3:
                st.metric("Average Predicted G3", f"{df_with_predictions['Predicted_G3'].mean():.2f}")


