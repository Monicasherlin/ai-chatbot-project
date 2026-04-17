let personality = "sweet";
let darkMode = true;

/* SET PERSONALITY + SHOW MESSAGE */
function setPersonality(type) {
    personality = type;

    document.getElementById("sweetBtn").classList.remove("active");
    document.getElementById("rudeBtn").classList.remove("active");

    let text = "";

    if (type === "sweet") {
        document.getElementById("sweetBtn").classList.add("active");
        text = "--- Sweet Mode 🌸 ---";
    } else {
        document.getElementById("rudeBtn").classList.add("active");
        text = "--- Rude Mode 😏 ---";
    }

    showModeMessage(text);
}

/* SHOW MODE MESSAGE */
function showModeMessage(text) {
    const chatBox = document.getElementById("chatBox");

    const div = document.createElement("div");
    div.classList.add("mode-msg");
    div.innerText = text;

    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

/* TOGGLE THEME */
function toggleTheme() {
    darkMode = !darkMode;
    document.body.className = darkMode ? "dark" : "light";
}

/* ADD MESSAGE */
function addMessage(text, type) {
    const chatBox = document.getElementById("chatBox");

    const div = document.createElement("div");
    div.classList.add("msg", type);
    div.innerText = text;

    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;

    return div;
}

/* TYPING ANIMATION */
function showTyping() {
    const chatBox = document.getElementById("chatBox");

    const typingDiv = document.createElement("div");
    typingDiv.classList.add("msg", "bot", "typing");
    typingDiv.innerText = "Bot is typing... ⏳";

    chatBox.appendChild(typingDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    return typingDiv;
}

/* SEND MESSAGE */
function sendMessage() {
    const input = document.getElementById("input");
    const message = input.value.trim();

    if (!message) return;

    addMessage(message, "user");

    const typing = showTyping();

    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message,
            personality: personality
        })
    })
    .then(res => res.json())
    .then(data => {
        typing.remove();
        addMessage(data.reply, "bot");
    });

    input.value = "";
}

/* ENTER KEY */
document.getElementById("input").addEventListener("keypress", function(e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});

/* DEFAULT MODE MESSAGE ON LOAD */
showModeMessage("--- Sweet Mode 🌸 ---");