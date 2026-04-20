import streamlit as st
import google.generativeai as genai

# 1. Connect to the AI (using the safe Streamlit secrets vault)
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-2.5-flash')

# 2. Function to ask AI for a BATCH of 5 sentences
def get_sentence_batch():
    prompt = """
    Generate 5 random, everyday English sentences useful for someone learning Spanish. 
    Put each sentence on a new line. 
    Do not include numbers, bullet points, quotes, or translations. Just the 5 English sentences.
    """
    response = model.generate_content(prompt)
    # This splits the AI's paragraph into a list of 5 separate sentences
    sentences = [s.strip() for s in response.text.split('\n') if s.strip()]
    return sentences

# 3. Setup the website structure
st.title("🇪🇸 Spanish Translation Practice")

# 4. Memory Management: Check if we need to fetch a new batch
if 'sentence_list' not in st.session_state or len(st.session_state.sentence_list) == 0:
    with st.spinner("Fetching a batch of new sentences..."):
        st.session_state.sentence_list = get_sentence_batch()

# Set the current sentence from the batch
if 'current_sentence' not in st.session_state:
    # Take the first sentence out of the list and make it the current one
    st.session_state.current_sentence = st.session_state.sentence_list.pop(0)

st.write("### Translate this to Spanish:")
st.info(st.session_state.current_sentence)

# The box where you type
user_translation = st.text_input("Your translation:")

# 5. When you click "Check My Answer"
if st.button("Check My Answer"):
    if user_translation:
        with st.spinner("Checking your translation..."):
            prompt = f"""
            Act as a friendly, expert Spanish tutor. 
            The original English sentence is: '{st.session_state.current_sentence}'. 
            The student translated it to Spanish as: '{user_translation}'. 
            Evaluate it. Tell them if they are right, gently correct any mistakes, 
            and give 1 or 2 natural, everyday ways to say it in Spanish. Keep it brief.
            """
            response = model.generate_content(prompt)
            st.success("Tutor's Feedback:")
            st.write(response.text)
    else:
        st.warning("Please type a translation first!")

# 6. The "Next" button
if st.button("Next Sentence"):
    # Clear the old sentence so the app knows to grab the next one from the list
    del st.session_state['current_sentence']
    st.rerun()
