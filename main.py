import streamlit as st

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Abdelrahman Mohamed Emam | Portfolio",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📌 Navigation")
section = st.sidebar.radio(
    "Go to",
    ["Home", "Projects", "Skills", "Certificates", "Contact"]
)

# ---------------- HOME ----------------
if section == "Home":
    st.title("👋 Abdelrahman Mohamed Emam")
    st.subheader("Data Scientist | Machine Learning Engineer | AI Specialist")

    st.write("""
    I am a **Data Scientist & Machine Learning Engineer** specializing in:
    - Machine Learning & Deep Learning
    - Computer Vision & NLP
    - End-to-End ML Pipelines
    - AI Application Deployment (Streamlit & Hugging Face)

    Passionate about transforming data into **actionable insights** and **AI-powered solutions**.
    """)

    st.markdown("### 🔗 Links")
    st.markdown("""
    - 📧 Email: abdelrahmanmohamedemam99@gmail.com  
    - 💼 [LinkedIn](https://www.linkedin.com/in/abdelrahman-mohamed-emam-2903ab28b)  
    - 🐙 [GitHub](https://github.com/AbdelrahmanMohamed75)  
    - 📊 [Kaggle](https://www.kaggle.com/abdelrahmanmohamed75)
    """)

# ---------------- PROJECTS ----------------
elif section == "Projects":
    st.title("🚀 Projects")

    st.markdown("### 🩺 Chest X-Ray Pneumonia Detection")
    st.write("""
    - **Type:** Deep Learning / Computer Vision  
    - **Models:** Custom CNN, ResNet (Transfer Learning)  
    - **Tools:** TensorFlow, Keras, OpenCV, Streamlit  
    - **Highlights:** Data augmentation, hyperparameter tuning, model deployment  
    """)
    st.markdown("[🔗 GitHub Repo](https://github.com/AbdelrahmanMohamed75/Chest-X-Ray-Pneumonia-Image-Classification-w-Convolutional-Neural-Networks-and-Transfer-Learning)")

    st.divider()

    st.markdown("### 🧠 Brain Stroke Detection")
    st.write("""
    - **Type:** Medical Image Classification  
    - **Models:** DenseNet121, ResNet50, VGG16, Custom CNN  
    - **Metrics:** Accuracy, Precision, Recall, AUC  
    - **Focus:** Model comparison & optimization  
    """)
    st.markdown("[🔗 GitHub Repo](https://github.com/AbdelrahmanMohamed75/Brain-Stroke-Image-Classification)")

    st.divider()

    st.markdown("### 💳 Fraud Detection using Machine Learning")
    st.write("""
    - **Type:** Classification (Imbalanced Data)  
    - **Models:** Logistic Regression, Random Forest, XGBoost  
    - **Techniques:** Class balancing, hyperparameter tuning  
    """)
    st.markdown("[🔗 GitHub Repo](https://github.com/AbdelrahmanMohamed75/Credit-Card-Fraud-detection-using-Machine-Learninig)")

    st.divider()

    st.markdown("### 📈 Company Analysis & Profit Prediction")
    st.write("""
    - **Type:** Data Analysis & Machine Learning  
    - **Techniques:** EDA, Feature Engineering, Model Comparison  
    - **Models:** Random Forest, Gradient Boosting, SVM, KNN  
    """)
    st.markdown("[🔗 GitHub Repo](https://github.com/AbdelrahmanMohamed75/Company-Analysis-and-Profit-Prediction)")

# ---------------- SKILLS ----------------
elif section == "Skills":
    st.title("🛠️ Skills")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Programming & Data")
        st.write("""
        - Python, Java, C++  
        - Pandas, NumPy  
        - SQL Server  
        """)

        st.subheader("Machine Learning")
        st.write("""
        - Scikit-learn, XGBoost  
        - Classification & Regression  
        - Clustering & Dimensionality Reduction  
        """)

    with col2:
        st.subheader("Deep Learning & AI")
        st.write("""
        - TensorFlow, Keras  
        - CNN, RNN, LSTM, GRU  
        - Transformers  
        """)

        st.subheader("Tools & Visualization")
        st.write("""
        - Streamlit, Power BI  
        - Git & GitHub  
        - Jupyter Notebook, VS Code  
        """)

# ---------------- CERTIFICATES ----------------
elif section == "Certificates":
    st.title("📜 Certificates")

    st.markdown("""
    - 🏅 **HCIA Big Data – Huawei**  
    - 🏅 **AI & Machine Learning Foundations – Microsoft**  
    - 🏅 **Artificial Intelligence Fundamentals – IBM**  
    - 🏅 **AI & Data Science Diploma – Instant Software Solutions**  
    - 🏅 **Sprints x Microsoft AI & ML Summer Camp**
    """)

# ---------------- CONTACT ----------------
elif section == "Contact":
    st.title("📬 Contact Me")

    st.write("""
    Feel free to reach out for:
    - Internships
    - Freelance projects
    - Research collaboration
    - Full-time opportunities
    """)

    st.markdown("""
    📧 **Email:** abdelrahmanmohamedemam99@gmail.com  
    💼 **LinkedIn:** https://www.linkedin.com/in/abdelrahman-mohamed-emam-2903ab28b  
    """)

    st.success("Thank you for visiting my portfolio 🙌")
