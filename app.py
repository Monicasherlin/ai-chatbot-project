from flask import Flask, render_template, request, jsonify
import random
import re

app = Flask(__name__)

# ---------------- MEMORY ---------------- #
last_reply = {}

# ---------------- NORMALIZER ---------------- #
def normalize(text):
    text = text.lower().strip()

    slang = {
        "wht": "what",
        "wat": "what",
        "r": "are",
        "u": "you",
        "ur": "your",
        "pls": "please",
        "plz": "please"
    }

    return " ".join([slang.get(w, w) for w in text.split()])

# ---------------- NO REPEAT ---------------- #
def no_repeat(user, category, options):
    last = last_reply.get((user, category))

    reply = random.choice(options)

    # If repeating, still reply but ensure variety
    if last == reply:
        return random.choice(options)

    last_reply[(user, category)] = reply
    return reply

# ---------------- MATH ---------------- #
def handle_math(message):
    pattern = r'^\d+(\s*[\+\-\*/]\s*\d+)+$'
    if re.match(pattern, message):
        try:
            return ("math", f"The answer is {eval(message)}")
        except:
            return ("math", "I couldn't calculate that.")
    return None

# ---------------- KNOWLEDGE ---------------- #
def handle_knowledge(message):
    if "ai" in message:
        return ("knowledge", "AI stands for Artificial Intelligence — machines that simulate human thinking.")
    if "vowel" in message:
        return ("knowledge", "Vowels are A, E, I, O, U.")
    return None

# ---------------- INTENTS ---------------- #
def handle_intents(message, personality, user_id):

    # GREETING
    if any(x in message for x in ["hi", "hello", "hey"]):
        if personality == "sweet":
            return ("greet", random.choice(["Hi 😊", "Hello 💖", "Hey there 👋"]))
        else:
            return ("greet", random.choice(["Hey.", "Yeah?", "Oh hi.", "Hello there."]))

    # HOW ARE YOU
    if "how are you" in message:
        if personality == "sweet":
            return ("status", "I'm doing great 😊 what about you?")
        else:
            return ("status", "I'm fine. Just here.")

    # WHAT ARE YOU DOING
    if "what are you doing" in message:
        if personality == "sweet":
            return ("chat", "Just chatting with you 😊")
        else:
            return ("chat", "Talking to you… obviously.")

    # MOTIVATION
    if any(x in message for x in ["bad", "sad", "tired", "motivate"]):
        if personality == "sweet":
            return ("motivation", no_repeat(user_id, "motivation", [
                "You're stronger than you think 💪",
                "One bad day doesn't define your life 💙",
                "Keep going — better days are coming 😊"
            ]))
        else:
            return ("motivation", no_repeat(user_id, "motivation_rude", [
                "Well… things happen. Keep going anyway.",
                "Not every day will be perfect, just move on.",
                "Yeah that sucks. But you’ll manage."
            ]))

    # JOKES
    if "joke" in message:
        return ("joke", no_repeat(user_id, "joke", [
            "Why don’t programmers like nature? Too many bugs 😄",
            "My computer said it needs a break… I said 'you already crashed' 😆",
            "Why was the math book sad? Too many problems 📘"
        ]))

    # PLAN
    if "plan" in message or "tomorrow" in message:
        return ("plan", no_repeat(user_id, "plan", [
            "Start small and stay consistent 📋",
            "Make a simple checklist and follow it step by step 😊",
            "Balance study + rest 💡"
        ]))

    # GOODBYE
    if "bye" in message:
        if personality == "sweet":
            return ("bye", "Bye 👋 take care!")
        else:
            return ("bye", "Alright. Bye.")

    return None

# ---------------- FALLBACK ---------------- #
def fallback(message):
    if len(message.split()) <= 2:
        return ("fallback", "Can you say a bit more? 😊")

    return ("fallback", random.choice([
        "Hmm 🤔 I didn’t get that fully.",
        "Can you rephrase it?",
        "Not sure I understood that."
    ]))

# ---------------- ROUTE ---------------- #
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    message = normalize(data.get("message", ""))
    personality = data.get("personality", "sweet")
    user_id = "default"

    # 1. math
    result = handle_math(message)
    if result:
        _, reply = result
        return jsonify({"reply": reply})

    # 2. knowledge
    result = handle_knowledge(message)
    if result:
        _, reply = result
        return jsonify({"reply": reply})

    # 3. intents
    result = handle_intents(message, personality, user_id)
    if result:
        _, reply = result
        return jsonify({"reply": reply})

    # 4. fallback
    _, reply = fallback(message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)