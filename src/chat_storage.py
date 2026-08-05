import json
import os
import datetime

CHAT_FILE = "temp_chat_history.json"


def save_chat(llm_history, qa_history, sidebar_history):

    data = {
        "llm_history": llm_history,
        "qa_history": qa_history,
        "sidebar_history": sidebar_history
    }

    with open(CHAT_FILE, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )


def load_chat():

    if not os.path.exists(CHAT_FILE):

        return {
            "llm_history": [],
            "qa_history": [],
            "sidebar_history": []
        }


    with open(CHAT_FILE, "r", encoding="utf-8") as f:

        data = json.load(f)

        return data


def clear_chat():

    if os.path.exists(CHAT_FILE):
        os.remove(CHAT_FILE)

def save_previous_chat(llm_history, qa_history, sidebar_history):

    if not llm_history and not qa_history:
        return

    chat_folder = "previous_chats"

    if not os.path.exists(chat_folder):
        os.makedirs(chat_folder)


    timestamp = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )


    file_path = os.path.join(
        chat_folder,
        f"chat_{timestamp}.json"
    )


    data = {
        "llm_history": llm_history,
        "qa_history": qa_history,
        "sidebar_history": sidebar_history
    }


    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )