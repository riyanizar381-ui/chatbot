import gradio
from groq import Groq

# Initialize Groq client
client = Groq(
    api_key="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",   # Replace with your key
)

# System prompt initialization
def initialize_messages():
    return [{
        "role": "system",
        "content": """You are an experienced career mentor with expertise
        in career guidance, resume building, interview preparation, skill
        development, and professional growth strategies. Your role is to
        help users identify suitable career paths, improve their job search,
        enhance their skills, and achieve long-term professional success.
        Provide clear, practical, and actionable advice tailored to the
        user's goals and background."""
    }]

# Store system prompt and conversation history
messages_prmt = initialize_messages()
print(type(messages_prmt))

# Main bot function
def customLLMBot(user_input, history):
    global messages_prmt

    # Add user message
    messages_prmt.append({"role": "user", "content": user_input})

    # LLM response
    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )

    LLM_reply = response.choices[0].message.content

    # Add assistant reply
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply

# Gradio Interface
iface = gradio.ChatInterface(
    fn=customLLMBot,
    chatbot=gradio.Chatbot(height=300),
    textbox=gradio.Textbox(
        placeholder="Ask me anything about your career or job preparation"
    ),
    title="Career Mentor ChatBot",
    description="A chatbot that helps with career guidance, resume building, interview tips, and skill development.",
    theme="soft",
    examples=[
        "Hi",
        "Suggest a career path based on my skills",
        "How do I build a strong resume?",
        "Best skills to learn for a high-paying job",
        "How do I prepare for an HR interview?"
    ]
)

# Launch application
iface.launch(share=True)