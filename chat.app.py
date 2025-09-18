import streamlit as st

st.title("💬 Chat with Love")

# Greeting
st.write("Hello love ❤️")

# Example details
name = "thulasi"
age = 22
st.write(f"My name is {name}, and I am {age} years old.")

# Input from user
name_input = st.text_input("What's your name?")
if name_input:
    st.write(f"Nice to meet you, {name_input}!")

# Mood selection
mood = st.text_input("How are you feeling today?")

if mood:
    mood_lower = mood.lower()
    if mood_lower == "happy":
        st.success("That's great to hear! Keep smiling 😊")
    elif mood_lower == "sad":
        st.warning("I'm sorry to hear that. Remember, after every storm comes a rainbow 🌈")
    elif mood_lower == "excited":
        st.info("Yay! Excitement is contagious! Let's share that joy 🎉")
    elif mood_lower == "tired":
        st.warning("Make sure to get some rest, love. You deserve it! 😴")
    elif mood_lower == "angry":
        st.error("Take a deep breath. I'm here for you ❤️")
    elif mood_lower == "bored":
        st.write("Let's find something fun to do together! 🎲")
    elif mood_lower == "hungry":
        st.write("How about we get some pizza? 🍕")
    else:
        st.write("Thanks for sharing! I hope you have a wonderful day 🌟")
