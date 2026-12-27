# WhatsApp AI Auto-Reply Bot 🤖

An AI-powered WhatsApp auto-reply bot built using Python and Google's Gemini API. It reads selected WhatsApp chat history, understands the conversation, generates a contextual reply, and sends it automatically.

This project was created as a hands-on learning experience to explore Python automation, API integration, and working with AI models.

## 📸 Demo & Screenshots

Visual demonstrations of the project can be added here.

### Screen Recording

<!-- Add a link to your project demonstration recording here. -->

[Watch the Project Demo](ADD_YOUR_SCREEN_RECORDING_LINK_HERE)

### Screenshots

<!-- Add screenshots inside an assets/screenshots folder and update these paths. -->

![AI-generated WhatsApp reply](assets/screenshots/generated-reply.png)

![Bot running in the terminal](assets/screenshots/terminal-output.png)

## ✨ Features

- **AI-Powered Replies:** Uses Google's Gemini API to generate contextual responses.
- **Natural Conversations:** Generates short, casual replies that match the tone and language of the conversation.
- **Hinglish Support:** Can respond naturally in English, Hindi, or Hinglish, depending on the chat.
- **WhatsApp Automation:** Uses PyAutoGUI to interact with WhatsApp through mouse and keyboard automation.
- **Clipboard Integration:** Uses Pyperclip to copy chat history and paste generated replies.
- **Chat Validation:** Uses regular expressions to check whether the copied text contains a valid WhatsApp chat format.
- **Emergency Stop:** Includes PyAutoGUI's failsafe feature to stop automation by moving the cursor to the top-left corner of the screen.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini API | AI response generation |
| Google Gen AI SDK | Gemini API integration |
| PyAutoGUI | Mouse and keyboard automation |
| Pyperclip | Clipboard operations |
| Python-dotenv | Loading API keys from environment variables |
| Regular Expressions (`re`) | WhatsApp chat validation |
| Keyboard | Keyboard input detection |

## ⚙️ How It Works

The bot follows a simple workflow:

1. Opens WhatsApp using PyAutoGUI.
2. Selects and copies the visible conversation history.
3. Validates the copied text using regular expressions.
4. Checks whether the latest message appears to be from someone else.
5. Sends the conversation history to Gemini through the API.
6. Receives an AI-generated reply.
7. Copies the reply to the clipboard.
8. Pastes and sends the reply on WhatsApp.

