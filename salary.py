# import streamlit as st
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import r2_score

# # Title
# st.title("Salary Prediction App")

# # Load dataset
# @st.cache_data
# def load_data():
#     df = pd.read_csv("salary_prediction.csv")
#     return df

# df = load_data()

# st.write("### Dataset Preview")
# st.dataframe(df.head())

# # Features and target
# X = df[["ExperienceYears", "EducationLevel", "SkillScore"]]
# y = df["Salary"]

# # Train test split
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Train model
# model = LinearRegression()
# model.fit(X_train, y_train)

# # Model evaluation
# y_pred = model.predict(X_test)
# r2 = r2_score(y_test, y_pred)

# st.write("### Model Performance")
# st.write("R² Score:", round(r2, 4))

# # User Inputs
# st.write("## Enter Employee Details")

# experience = st.number_input("Experience (Years)", min_value=0, max_value=50, value=5)
# education = st.number_input("Education Level (1-5)", min_value=1, max_value=5, value=3)
# skill = st.slider("Skill Score", min_value=0, max_value=100, value=70)

# # Prediction
# if st.button("Predict Salary"):
#     new_data = [[experience, education, skill]]
#     predicted_salary = model.predict(new_data)
#     st.success(f"Predicted Salary: {round(predicted_salary[0], 2)}")



import streamlit as st

# Transparent Background CSS
st.markdown(
    """
    <style>
    /* Main app background */
    .stApp {
        background-color: rgba(0, 0, 0, 0);  /* Fully transparent */
    }

    /* Make main container transparent */
    .block-container {
        background-color: rgba(0, 0, 0, 0);
    }

    /* Optional: Transparent sidebar */
    section[data-testid="stSidebar"] {
        background-color: rgba(0, 0, 0, 0);
    }

    /* Optional: Add background image with transparency */
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1551288049-bebda4e38f71");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True
)
























