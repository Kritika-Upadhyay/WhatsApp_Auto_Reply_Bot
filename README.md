# WhatsApp AI Auto-Reply Bot 🤖

An AI-powered WhatsApp auto-reply bot built using Python and Google's Gemini API. It reads selected WhatsApp chat history, understands the conversation, generates a contextual reply, and sends it automatically.

This project was created as a hands-on learning experience to explore Python automation, API integration, and working with AI models.

---

## 🎥 Project Demo

Watch the screen recording to see the bot in action, from reading
WhatsApp chat history to generating and sending an AI-powered reply.


https://github.com/user-attachments/assets/e361c701-ab3d-4fa3-9944-f6fec880f889


---

## ✨ Features

- **AI-Powered Replies:** Uses Google's Gemini API to generate contextual responses.
- **Natural Conversations:** Generates short, casual replies that match the tone and language of the conversation.
- **Hinglish Support:** Can respond naturally in English, Hindi, or Hinglish, depending on the chat.
- **WhatsApp Automation:** Uses PyAutoGUI to interact with WhatsApp through mouse and keyboard automation.
- **Clipboard Integration:** Uses Pyperclip to copy chat history and paste generated replies.
- **Chat Validation:** Uses regular expressions to check whether the copied text contains a valid WhatsApp chat format.
- **Emergency Stop:** Uses PyAutoGUI's failsafe. Move the cursor to the top-left corner to stop automation.
  
---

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

---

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

---

## 📂 Project Structure

```text
WhatsApp_Auto_Reply_Bot/
│
├── bot.py              # Main automation script
├── Client.py           # Gemini API integration
├── .gitignore          # Excludes sensitive and unnecessary file
├── Test.py
├── get_cursor.py
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Windows
- Python 3.14 or a compatible Python version
- WhatsApp Desktop or WhatsApp Web
- A Google Gemini API key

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
.\chatbot_env\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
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

---

## 🧠 Learning Journey & Development

This project was inspired by a WhatsApp automation tutorial by **CodeWithHarry**.

I followed the tutorial to understand how Python can interact with desktop applications and automate repetitive tasks. Instead of simply copying the code, I worked through the implementation, understood the logic, tested different parts, and made changes to adapt the project to my requirements.

I worked through the tutorial step by step, understood the existing implementation, and adapted it to my requirements by integrating Gemini instead of OpenAI.

---

### My Contributions & Customisations

- Replaced the tutorial's OpenAI API implementation with Google's Gemini API.
- Integrated the Google Gen AI SDK to generate responses.
- Created custom system instructions to make replies sound more natural and conversational.
- Added support for English, Hindi, and Hinglish responses.
- Used regular expressions to validate copied WhatsApp chat history.
- Added clipboard clearing before copying new chat data to avoid using stale clipboard content.
- Added PyAutoGUI's failsafe mechanism for emergency stopping.
- Debugged and tested the interaction between WhatsApp, Python automation, and the Gemini API.

I also used AI assistance during development to understand unfamiliar concepts, troubleshoot errors, and improve the implementation.

---

## 🧩 Challenges & What I Learned

Building this project helped me understand several concepts beyond basic Python programming.

Some of the challenges I encountered were:

- **API Integration:** Understanding how to connect Python with an external AI model and retrieve generated responses.
- **Environment Variables:** Learning how to store and access API keys securely using `.env` files.
- **Clipboard Handling:** Understanding how to copy, clear, and retrieve clipboard data.
- **Desktop Automation:** Working with mouse movements, clicks, keyboard shortcuts, and screen coordinates using PyAutoGUI.
- **Regular Expressions:** Validating copied WhatsApp messages using patterns.
- **Debugging:** Handling unexpected clipboard content, automation errors, and API availability issues.

---

## ⚠️ Current Limitations

This is a beginner-level learning project and is not intended to be a production-ready automation tool.

- Chat history is sent to the Gemini API for response generation. Avoid processing sensitive or private conversations without appropriate permission.
- It relies on fixed screen coordinates, so changes in screen layout may affect its functionality.
- Message detection is based on a basic sender-name check and may not work reliably in every situation.
- Duplicate replies may occur because robust message tracking has not yet been implemented.
- The bot currently sends generated replies automatically without a manual approval step.
- It requires WhatsApp to remain open and accessible on the desktop.

**Safety note:** Test the bot carefully in a controlled conversation. Do not use it unattended, as it may send an incorrect or repeated reply.

---

## 👩‍💻 About Me

**Kritika Upadhyay**

First-year Computer Science and Engineering student specialising in Artificial Intelligence and Machine Learning.

Currently exploring Python, C programming, AI/ML, and software development through hands-on projects.

- **GitHub:** [Kritika-Upadhyay](https://github.com/Kritika-Upadhyay)
- **LinkedIn:** [Kritika Upadhyay](https://linkedin.com/in/kritika-u-131189421)

---

## 🙌 Acknowledgements

- **CodeWithHarry** – For the original tutorial that inspired this project and helped me understand the fundamentals of WhatsApp automation.
- **Google Gemini API** – For AI-powered response generation.
- **ChatGPT** – For assistance with understanding concepts, debugging, and improving the implementation.

---

*Built as a learning project to explore Python automation and AI integration. More improvements may come as I continue learning.*
