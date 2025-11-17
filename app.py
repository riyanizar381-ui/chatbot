import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def initialize_messages():
    return [{
        "role": "system",
        "content": """You are an experienced career mentor with expertise
        in career guidance, resume building, interview preparation, skill
        development, and professional growth strategies. Your role is to
        help users identify suitable career paths, improve their job search,
        enhance their skills, and achieve long-term professional success."""
    }]

messages_prmt = initialize_messages()

def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )

    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})
    return LLM_reply
    import gradio as gr

custom_css = """
body {
    background-image: url('https://i.ibb.co/5L1bP0y/cooking-background.jpg');
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

.gradio-container {
    background: transparent !important;
}

/* Chatbot box */
#chatbot {
    border: 3px solid black;
    border-radius: 15px;
    background: rgba(255, 255, 255, 0.9);
}

/* Textbox */
#textbox {
    border: 3px solid black !important;
    background-color: #fff5e6 !important;
}

/* Line separator */
.line {
    width: 100%;
    height: 4px;
    background-color: #ff6f3c;
    margin: 10px 0;
    border-radius: 3px;
}

/* Style example buttons */
.gradio-container .example {
    border: 2px solid black !important;
    background-color: #ffbd59 !important;
    color: black !important;
    padding: 8px !important;
    font-weight: bold !important;
    border-radius: 10px !important;
}
"""



iface = gr.ChatInterface(
    fn=customLLMBot,
    chatbot=gr.Chatbot(height=300),
    textbox=gr.Textbox(placeholder="Ask me anything about your career or job preparation"),
    title="Career Mentor ChatBot",
    description="A chatbot that helps with career guidance, resume building, interview tips and skill development.",
    theme="soft",
    examples=[
        "Suggest a career path based on my skills",
        "How do I build a strong resume?",
        "Best skills to learn for a high-paying job",
        "How do I prepare for an HR interview?"
    ],
        css=custom_css
)

iface.launch()