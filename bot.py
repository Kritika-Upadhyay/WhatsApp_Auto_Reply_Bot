from Client import generate_response
import pyautogui
import time
import re
import pyperclip
import keyboard

pyautogui.FAILSAFE = True


def is_last_message_from_sender(chat_log, sender_name = "🖤Kritika 크리티카🩷"):
    # Split the chat log to get the last message
    messages = chat_log.strip().split("] ")[-1]

    if sender_name in messages:
        return False

    return True


# Step 1: Click on the Whatsapp icon at coordinates (1183, 1047)
pyautogui.click(1183, 1047)
time.sleep(1) # Wait for 1 second to ensure the click is registered

while True:
    last_processed_message = ""

    # Emergency Stop
    if keyboard.is_pressed('esc'):
        print("Stopping chatbot...")
        break
    time.sleep(0.5)

    # Step 2: Select the conversation
    pyautogui.moveTo(741, 280)
    pyautogui.mouseDown(button='left')
    pyautogui.moveTo(1818, 899, duration=2, tween=pyautogui.easeInOutQuad)
    pyautogui.mouseUp(button='left')

    # Step 3: Copy the selected text to the clipboard
    pyperclip.copy("")
    pyautogui.hotkey('ctrl', 'c')
    pyautogui.click(1138, 481)
    time.sleep(2) # Wait for 2 second to ensure the copy command is completed

    # Step 4: Retrieve the text from the clipboard and store it in a variable
    chat_history = pyperclip.paste()
    if not re.search(r'^\[\d{1,2}:\d{2}\s?(?:AM|PM),\s?\d{1,2}/\d{1,2}/\d{4}\]\s+.+?:', chat_history, re.MULTILINE):
        print("No valid WhatsApp chat found. Skipping...")
        continue

    # Step 5: Print the copied text to verify
    print(chat_history)
    print(is_last_message_from_sender(chat_history))

    if is_last_message_from_sender(chat_history):
        # Step 6: Generate the response using Gemini
        response = generate_response(chat_history)
        print(response)
        pyperclip.copy(response)

        # Step 7: Click at coordinates (1045, 975)
        pyautogui.click(1045, 975)
        time.sleep(1) # Wait for 1 second to ensure the click is registered

        # Step 8: Paste the text
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1) # Wait for 1 second to ensure the paste command is completed

        # Step 9: Press Enter
        pyautogui.press('enter')