
import os
import gradio as gr
from rag import ask_question

def chat(message, history):
    answer = ask_question(message)
    return answer

custom_css = """
.gradio-container {
    background: linear-gradient(135deg, #f3e8ff, #e0e7ff, #fce7f3) !important;
    font-family: 'Segoe UI', sans-serif;
}

#main-header {
    background: linear-gradient(110deg, #6d28d9, #9333ea, #db2777);
    padding: 30px;
    border-radius: 22px;
    text-align: center;
    color: white;
    margin: 15px auto 20px auto;
    box-shadow: 0 8px 25px rgba(109, 40, 217, 0.25);
}

#main-header h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 8px;
}

#main-header p {
    color: #fce7f3;
    font-size: 15px;
}

#features {
    text-align: center;
    margin: 15px 0 22px 0;
}

.feature {
    display: inline-block;
    background: white;
    color: #6d28d9;
    padding: 9px 17px;
    margin: 5px;
    border-radius: 20px;
    font-weight: 600;
    box-shadow: 0 3px 10px #ddd;
}

#chat-area {
    background: white;
    border: 2px solid #e9d5ff;
    border-radius: 20px;
    padding: 15px;
    box-shadow: 0 8px 25px rgba(91, 33, 182, 0.12);
}

button {
    background: linear-gradient(90deg, #7c3aed, #c026d3) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
}

button:hover {
    opacity: 0.9;
}

footer {
    display: none !important;
}


/* Question input box */
#chat-area textarea {
    background: #f3e8ff !important;
    color: #4c1d95 !important;
    border: 2px solid #c084fc !important;
    border-radius: 14px !important;
    font-size: 16px !important;
    padding: 14px !important;
}

/* Placeholder text */
#chat-area textarea::placeholder {
    color: #8b5cf6 !important;
    opacity: 1 !important;
}

/* Input box focus */
#chat-area textarea:focus {
    border: 2px solid #9333ea !important;
    box-shadow: 0 0 8px #d8b4fe !important;
}

"""

with gr.Blocks(title="AI Placement Preparation Assistant") as demo:

    gr.HTML("""
    <div id="main-header">
        <h1>🎓 AI Placement Preparation Assistant</h1>
        <p>Your Smart Companion for Placement Success</p>
    </div>
    """)

    gr.HTML("""
    <div id="features">
        <span class="feature">🐍 Python</span>
        <span class="feature">☕ Java</span>
        <span class="feature">🗄️ SQL</span>
        <span class="feature">🧠 Aptitude</span>
        <span class="feature">💼 HR Interview</span>
    </div>
    """)

    with gr.Column(elem_id="chat-area"):
        gr.Markdown("### 💬 Ask Your Placement Questions")
        """gr.ChatInterface(
            fn=chat,
            chatbot=gr.Chatbot(height=430),
            textbox=gr.Textbox(
                placeholder="✨ Type your question here...",
                lines=1
            ),
            examples=[
                "What is Python?",
                "Explain the four pillars of OOP in Java.",
                "What is a primary key in SQL?",
                "How can I prepare for an HR interview?"
            ],
            submit_btn="🚀 Send"
        )"""


        gr.ChatInterface(
            fn=chat,
            chatbot=gr.Chatbot(
                height=430,
                placeholder="💜 Start your placement preparation..."
            ),
            textbox=gr.Textbox(
                placeholder="Ask anything about your learning...",
                lines=1,
                max_lines=4,
                submit_btn=True,
                stop_btn=False,
                container=False
            ),

            examples=[
                "What is Python?",
                "Explain OOP concepts",
                "What is SQL?",
                "How to prepare for HR interview?"
            ]
        )


    gr.Markdown(
        "<center>💜 Powered by Gemini AI | Built for Placement Preparation</center>"
    )

demo.launch(
    theme=gr.themes.Soft(
        primary_hue="violet",
        secondary_hue="pink",
        neutral_hue="slate"
    ),
    css=custom_css
)


"""demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860)),
    theme=gr.themes.Soft(
        primary_hue="violet",
        secondary_hue="pink",
        neutral_hue="slate"
    ),
    css=custom_css
)"""
