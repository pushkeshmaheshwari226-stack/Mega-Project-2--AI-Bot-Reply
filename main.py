from openai import OpenAI
import pyautogui
import time
import pyperclip

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key="API KEY HERE")

last_processed = ""


def get_last_message_if_from_sender(chat_log, sender_name="Bhavya 🤡🗡️"):
    if chat_log is None:
        return None
    try:
        last_msg = chat_log.strip().split("/2024] ")[-1]
        if sender_name in last_msg:
            return last_msg
    except:
        return None
    return None


# Focus the chat app once
pyautogui.click(1071, 1070)
time.sleep(1)

while True:
    time.sleep(5)

    # Select and copy the chat history
    pyautogui.moveTo(723, 478)
    pyautogui.dragTo(1847, 891, duration=2.0, button="left")
    pyautogui.hotkey("ctrl", "c")
    time.sleep(1)
    pyautogui.click(1868, 891)

    chat_history = pyperclip.paste()
    last_msg = get_last_message_if_from_sender(chat_history)

    if last_msg and last_msg != last_processed:
        print("New message detected:", last_msg)
        last_processed = last_msg

        completion = client.chat.completions.create(
            model="tngtech/deepseek-r1t2-chimera:free",
            messages=[
                {
                    "role": "system",
                    "content": "You're an Indian named Pushkesh who replies in Hindi-English mix. "
                    "Keep replies short (1-2 lines), funny, and don't use timestamps or names.",
                },
                {"role": "user", "content": last_msg},
            ],
            extra_body={"max_tokens": 50},
        )

        response = str(completion.choices[0].message.content.strip())
        pyperclip.copy(response)

        # Send the reply
        pyautogui.click(828, 975)
        time.sleep(1)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("enter")
        print("Sent:", response)
    else:
        print("No new message from Bhavya.")
