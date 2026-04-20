import streamlit as st
import google.generativeai as genai

# 1. Connect to the AI
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-2.5-flash') # Make sure this matches the one that worked!

# 2. Function to ask AI for a brand new sentence
def generate_english_sentence():
    prompt = """
    Generate a single, random, everyday English sentence. 
    It should be useful for someone learning Spanish to practice translating. 
    Do not include any translations, quotes, or extra conversational text. Just the English sentence.
    """
    response = model.generate_content(prompt)
    return response.text.strip()

# 3. Setup the website structure
st.title("🇪🇸 Spanish Translation Practice")

# Generate the very first sentence when you open the app
if 'current_sentence' not in st.session_state:
    with st.spinner("Generating your first sentence..."):
        st.session_state.current_sentence = generate_english_sentence()

st.write("### Translate this to Spanish:")
st.info(st.session_state.current_sentence)

# The box where you type
user_translation = st.text_input("Your translation:")

# 4. The Magic: When you click "Check My Answer"
if st.button("Check My Answer"):
    if user_translation:
        with st.spinner("Checking your translation..."):
            # Give the AI its tutor instructions
            prompt = f"""
            Act as a friendly, expert Spanish tutor. 
            The original English sentence is: '{st.session_state.current_sentence}'. 
            The student translated it to Spanish as: '{user_translation}'. 
            Evaluate it. Tell them if they are right, gently correct any mistakes, 
            and give 1 or 2 natural, everyday ways to say it in Spanish. Keep it brief.
            """
            # Get the AI's response and show it
            response = model.generate_content(prompt)
            st.success("Tutor's Feedback:")
            st.write(response.text)
    else:
        st.warning("Please type a translation first!")

# 5. The "Next" button (Now generates infinitely!)
if st.button("Next Sentence"):
    with st.spinner("Thinking of a new sentence..."):
        st.session_state.current_sentence = generate_english_sentence()
    st.rerun()