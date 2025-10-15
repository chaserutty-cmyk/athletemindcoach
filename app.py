import streamlit as st
import random

# ----------------------------
# 🧠 Context and Memory
# ----------------------------
context = {
    "messages": [],
    "training_days": 0,
    "emotion": None,
    "goals": []
}

# ----------------------------
# 🤖 Chatbot Logic
# ----------------------------
def get_ai_response(user_input):
    user_input_lower = user_input.lower()
    context["messages"].append(user_input)

    # Emotion detection
    if any(word in user_input_lower for word in ["nervous", "anxious", "scared", "worried"]):
        context["emotion"] = "nervous"
        return random.choice([
            "It's normal to feel nervous before a game. Trust your training and focus on execution.",
            "Deep breaths! Use this energy to sharpen your concentration.",
            "Channel your nervousness into focus — your mind can be your strongest ally."
        ])

    elif any(word in user_input_lower for word in ["excited", "ready", "pumped"]):
        context["emotion"] = "excited"
        return random.choice([
            "Love that energy! Keep it focused and sharp.",
            "Your excitement is your advantage — use it wisely.",
            "Stay confident and controlled. You’re ready for this!"
        ])

    # Training tracking
    elif any(word in user_input_lower for word in ["train", "practice", "week", "workout", "reps"]):
        context["training_days"] += 1
        return random.choice([
            f"Great job! You've trained for {context['training_days']} day(s). Consistency builds champions.",
            "Your dedication will pay off — keep pushing!",
            "Remember, rest and recovery are just as important as hard work."
        ])

    # Goal tracking
    elif any(word in user_input_lower for word in ["goal", "target", "plan", "achieve", "progress"]):
        context["goals"].append(user_input)
        return random.choice([
            "That's a solid goal! Break it into small steps each day.",
            "Tracking progress helps turn goals into achievements.",
            "Focus on habits that move you closer to your target daily."
        ])

    # Game situations
    elif any(word in user_input_lower for word in ["game", "match", "competition"]):
        if context["emotion"] == "nervous":
            return "Focus on your preparation and trust your skills — you’ve trained for this moment."
        elif context["emotion"] == "excited":
            return "Channel your excitement into focus and perform at your best!"
        else:
            return random.choice([
                "Visualize success and stay present during the game.",
                "Remember, mindset wins before the first whistle.",
                "Stay calm, play smart, and give your best effort."
            ])

    # Mindset and motivation
    elif any(word in user_input_lower for word in ["mindset", "focus", "concentration", "attention"]):
        return random.choice([
            "Strong mindset is key — stay present and in control.",
            "Visualize your success before acting — your brain loves practice.",
            "Control your focus, not the outcome. One step at a time."
        ])

    elif any(word in user_input_lower for word in ["motivation", "tired", "lazy"]):
        return random.choice([
            "Even small steps count — keep moving forward!",
            "Focus on what you can control today, one play at a time.",
            "Consistency beats intensity — stick to your routine."
        ])

    # Greetings
    elif any(word in user_input_lower for word in ["hi", "hello", "hey"]):
        return random.choice([
            "Hey! Ready to train today?",
            "Hello! Let’s get your mindset strong!",
            "Hi there! How’s your focus today?"
        ])

    # Default response
    else:
        if context["training_days"] > 0:
            return random.choice([
                f"You've trained for {context['training_days']} day(s). Keep building on that consistency!",
                "Remember to mix focus, rest, and intensity for the best results.",
                "Your dedication is paying off. Stay sharp!"
            ])
        elif context["goals"]:
            return random.choice([
                f"Keep working toward your goal: '{context['goals'][-1]}'",
                "Small steps every day add up to big results. Keep going!",
                "Review your progress and adjust your plan if needed."
            ])
        else:
            return random.choice([
                "Tell me more about your training or mindset today.",
                "Interesting! How are you preparing for your game?",
                "Keep going! Focus on what you can control today."
            ])

# ----------------------------
# 💻 Streamlit UI Setup
# ----------------------------
st.set_page_config(page_title="Athlete Mind Coach", page_icon="🏋️", layout="wide")

# Sidebar
with st.sidebar:
    st.title("🏋️ Athlete Mind Coach")
    st.caption("A psychology-inspired AI chatbot that helps athletes improve mindset and motivation.")
    st.markdown("---")
    st.markdown("**👩‍💻 Built by:** Chase Noelle")
    st.markdown("**🎓 Major:** Psychology | **Minor:** Computer Science + AI")
    st.markdown("**💡 Focus:** UX Engineering | HCI | Data Analytics | AI Design")
    st.markdown("---")
    st.markdown("🧠 *Exploring how psychology meets AI through interactive design.*")

# Main chat area
st.title("🧠 Athlete Mind Coach")
st.markdown("This chatbot uses behavioral psychology principles to simulate mindset coaching for athletes.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("Type your message here...")

if user_input:
    response = get_ai_response(user_input)
    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("CoachBot", response))

for role, message in st.session_state.chat_history:
    if role == "You":
        st.chat_message("user").markdown(message)
    else:
        st.chat_message("assistant").markdown(message)

# Footer
st.markdown("---")
st.caption("© 2025 Chase Noelle | Psychology x AI | Built with Streamlit")
