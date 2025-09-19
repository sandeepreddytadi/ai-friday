import streamlit as st
import requests
import uuid

# ---------------------
# Card options with URLs and card_type keys
# ---------------------
card_options = {
    "PIXEL Play Credit Card": {
        "url": "https://www.hdfcbank.com/personal/pay/cards/credit-cards/pixel-play-credit-card",
        "card_type": "pixel"
    },
    "Freedom Credit Card": {
        "url": "https://www.hdfcbank.com/personal/pay/cards/credit-cards/freedom-card-new",
        "card_type": "freedom"
    },
    "Diners Club Privilege Credit Card": {
        "url": "https://www.hdfcbank.com/personal/pay/cards/credit-cards/diners-privilege",
        "card_type": "diners"
    }
}

# ---------------------
# Profession & Salary Options
# ---------------------
profession_options = ["Engineer", "Doctor", "Teacher", "IT Professional", "Government Employee", "Entrepreneur", "Student"]
salary_options = ["₹2,00,000", "₹5,00,000", "₹10,00,000", "₹15,00,000", "₹20,00,000+"]

# Sample questions for dropdown (now used directly as the question selector)
sample_questions = [
    "What are the travel benefits?",
    "Display the complete summary of the card benefits?",
    "Does this card offer cashback?",
    "What is the annual fee?",
    "Are there dining discounts?",
    "What rewards can I earn?"
]

# Convert salary string to number
def parse_salary(salary_str):
    return int(salary_str.replace("₹", "").replace(",", "").replace("+", ""))

# ---------------------
# Page Configuration
# ---------------------
st.set_page_config(
    page_title="Credit Card Explainer",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------
# Header / Hero Section
# ---------------------
st.markdown("##")
col1, col2 = st.columns([1.5, 1])
with col1:
    st.markdown("### 💳 Welcome to")
    st.markdown(
        "<h1 style='font-size: 50px; color: #FF4B4B;'>Credit Card Benefits Explainer Agent</h1>", 
        unsafe_allow_html=True
    )
    st.markdown("#### Get personalized insights about credit cards")
with col2:
    st.image("credit_card_mockup.jpg", caption="Your Premium Card", use_container_width=True)

st.markdown("---")

# ---------------------
# User Input Form
# ---------------------
# Outside the form: Question input mode & dynamic input
st.markdown("## 🧾 Tell us about yourself")

selected_card = st.selectbox("Choose a Credit Card", list(card_options.keys()))
selected_profession = st.selectbox("Select Your Profession", profession_options)
selected_salary = st.selectbox("Select Your Annual Salary", salary_options)

# Question Mode (radio + dynamic input)
question_input_mode = st.radio(
    "How would you like to ask your question?",
    ("Choose from sample questions", "Ask your own question")
)

# Show appropriate input based on selection
if question_input_mode == "Choose from sample questions":
    user_question = st.selectbox("Select a question", sample_questions, key="question_select")
else:
    user_question = st.text_input("Enter your question", key="question_input")

# Submit button inside form
with st.form("card_selection_form"):
    submit = st.form_submit_button("Ask Now")

# ---------------------
# On Submit: Send POST request to backend
# ---------------------
if submit:
    if not user_question or user_question.strip() == "":
        st.warning("Please enter or select a question before submitting.")
    else:
        selected_data = card_options[selected_card]
        session_id = str(uuid.uuid4())  # hidden internal session ID
        
        payload = {
            "customer_info": {
                "profession": selected_profession,
                "salary": parse_salary(selected_salary),
                "card_type": selected_data["card_type"]
            },
            "user_question": user_question.strip(),
            "url": selected_data["url"],
            "session_id": session_id
        }

        st.markdown("### 🤖 Response from Agent")
        with st.spinner("Contacting backend and thinking..."):
            try:
                backend_url = "http://localhost:8000/ask"
                response = requests.post(backend_url, json=payload)

                if response.status_code == 200:
                    result = response.json()
                    st.success("✅ Here's the answer:")
                    st.write(result.get("answer", "No answer returned."))
                else:
                    st.error(f"❌ Backend error: {response.status_code}")
                    st.text(response.text)
            except requests.exceptions.RequestException as e:
                st.error(f"⚠️ Failed to connect to backend: {e}")

# ---------------------
# Footer
# ---------------------
st.markdown("---")
st.markdown("© 2025 TCS AI Friday. | For demo purposes only.")
