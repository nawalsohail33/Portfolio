import streamlit as st

st.set_page_config(page_title="NawalGPT 🤖", page_icon="🧠")

st.title("Meet NawalGPT 🤖✨")
st.write("Click a button to learn more about Nawal Sohail! 👇")

responses = {
    "Education": "🎓 I am studying Artificial Intelligence at CUST and I am currently in my third year! I’ve done more debugging than sleeping during finals week. 😂💻",

    "Projects": """
🛠️ Here are a couple of my favorite projects:

**1. AI Medical Assistant 🏥**  
I used synthetic data to simulate real-world medical symptoms and trained a model using **TF-IDF vectorization** and **Logistic Regression** to predict both diseases and the required medical specialist — all from **voice input**! 🗣️  
The assistant listens via microphone, processes the input, identifies likely illnesses, and suggests who to visit — kind of like a doctor with WiFi.

**2. Business Lead Generator 💼**  
Data was fetched using an API (in Norwegian 🇳🇴!), translated and cleaned to remove noise. Then I used **TF-IDF vectorization** and **Cosine Similarity** to match user-provided services with potential leads.  
Basically, I taught a bot to network better than most humans. 🤖💼
""",

    "Skills": "🧠 Python, Django, Figma, UI/UX Design, Machine Learning, Web Dev, Data Cleaning, and Professional Procrastination (I mean... time management ⏱️).",

    "Experience": "💼 I’ve worked on self-driven AI projects and have experience convincing my friends AI isn’t just ChatGPT. 😅"
    "Besides that I have interned at a startup and got hands-on experience in Django",

    "Why CERN?": """
🚀 Why CERN?

Because I want to be surrounded by the smartest particles in the universe — both literal and human. 🧪✨  
It's like being offered a chance to join the Avengers, but instead of saving the world with superpowers, you’re debugging code and accelerating particles.

Also, I once dreamt of chasing the Higgs Boson down a collider tunnel. Coincidence? I think not. 😎🔬
"""
}

col1, col2,col3,col4 = st.columns(4)

if st.button("🎓 Education"):
    st.markdown(f"**NawalGPT**: {responses['Education']}")

if st.button("🛠️ Projects"):
    st.markdown(responses['Projects'])

if st.button("🧠 Skills"):
    st.markdown(f"**NawalGPT**: {responses['Skills']}")

if st.button("💼 Experience"):
    st.markdown(f"**NawalGPT**: {responses['Experience']}")

# Extra section: Why CERN?
st.divider()
if st.button("🚀 Why CERN?"):
    st.markdown(responses["Why CERN?"])
