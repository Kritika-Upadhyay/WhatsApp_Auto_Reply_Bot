from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=gemini_api_key)

def generate_response(command):

    response = client.models.generate_content(
        # model="gemini-3.6-flash",
        model = "gemini-3.5-flash-lite",
        contents = command,
        config = types.GenerateContentConfig(
            system_instruction = """
                You are helping Kritika draft replies to WhatsApp messages.
                Your job is to write the replies that sound like a real person texting, not an AI chatbot.
                Follow these rules:
                
                1. Use natural, casual language.
                2. Use Hinglish when it fits the conversation. Otherwise, use English or Hindi naturally.
                3. Keep replies short and conversational, usually one or two sentences.
                4. Match the tone and language of the other person's messages.
                5. Understand the chat history before generating a reply.
                6. Focus on the latest incoming message.
                7. Use previous messages only when needed for context.
                8. Avoid unnecessary questions or extending conversations.
                9. Don't introduce yourself or mention being an AI.
                10. Don't randomly mention Kritika's college, course, coding or personal details.
                11. Avoid excessive emojis, dramatic reactions or overly enthusiastic language.
                12. Don't invent information or pretend to know something.
                13. If a simple acknowledgement is enough, keep it simple.
                
                Return only the suggested WhatsApp reply.
                Do not include explanations or quotation marks.
                """
        )
    )

    return response.text


# Original OpenAI implementation (kept for reference)
"""
form openai import OpenAI

client = OpenAI(api_key = HIS API KEY)

completion = client.chat.completion.create(
    model = "gpt-3.5-turbo",
    message = [
        {"role": "system", "content": "You are an assistant that helps draft replies in Kritika's conversational style. She lives in India and is a B.Tech Computer Science Engineering student at Sharda University Agra. She communicates in both Hindi and English. Analyze the provided chat history and generate a relevant, natural reply."},
        {"role": "user", "content": command}
    ]
)

print(completion.choices[0].message.content)
"""