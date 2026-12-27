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

## 📂 Project Structure

```text
WhatsApp_Auto_Reply_Bot/
│
├── bot.py              # Main automation script
├── Client.py           # Gemini API integration
├── .env                # Stores the Gemini API key
├── .gitignore          # Excludes sensitive and unnecessary files
└── README.md
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Kritika-Upadhyay/WhatsApp_Auto_Reply_Bot.git
```

### 2. Navigate to the Project Directory

```bash
cd WhatsApp_Auto_Reply_Bot
```

### 3. Create a Virtual Environment

```bash
python -m venv chatbot_env
```

Activate it on Windows:

```powershell
.\chatbot_env\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install google-genai python-dotenv pyautogui pyperclip keyboard
```

### 5. Configure the Gemini API Key

Create a `.env` file in the project directory and add your API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

### 6. Run the Project

Make sure WhatsApp is open and logged in, then run:

```bash
python bot.py
```

**Note:** This project uses screen coordinates for mouse automation. The coordinates may need to be adjusted according to your screen resolution and WhatsApp window layout.

