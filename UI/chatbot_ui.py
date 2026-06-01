# pyrefly: ignore [missing-import]
import ttkbootstrap as tb

from tkinter import scrolledtext

from services.chatbot_service import ChatbotService


# UI class for the AI Fitness Chatbot screen
class ChatbotUI:

    def __init__(self, root):

        # ================= MAIN FRAME =================

        self.frame = tb.Frame(root)

        self.frame.pack(
            fill="both",
            expand=True
        )

        # ================= TITLE LABEL =================

        tb.Label(
            self.frame,
            text="AI Fitness Assistant",
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        # ================= CHAT DISPLAY BOX =================
        # Scrollable text area to display the conversation history

        self.chat_box = scrolledtext.ScrolledText(
            self.frame,
            height=20
        )

        self.chat_box.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # ================= BOTTOM INPUT BAR =================
        # Frame containing the text entry and send button
        bottom = tb.Frame(self.frame)

        bottom.pack(
            fill="x",
            padx=10,
            pady=10
        )

        # Text entry field for user to type their question
        self.question_entry = tb.Entry(
            bottom
        )

        self.question_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5
        )

        # Send button to submit the question to the AI
        tb.Button(
            bottom,
            text="Send",
            bootstyle="success",
            command=self.send_message
        ).pack(side="right")

    # ======================================================
    # SEND MESSAGE
    # Reads user input, displays it in the chat box,
    # calls the AI service, and shows the response
    # ======================================================

    def send_message(self):

        question = self.question_entry.get()

        # Do nothing if the input is empty
        if not question:
            return

        # Display user's message in the chat box
        self.chat_box.insert(
            "end",
            f"\nYou: {question}\n"
        )

        # Force UI refresh so the message appears before waiting for AI
        self.chat_box.update()

        # Send question to AI and get response
        try:
            answer = ChatbotService.ask_ai(
                question
            )
        except Exception as e:
            answer = "Error: Could not connect to local AI assistant. Please ensure Ollama is running on your machine with the tinyllama model."

        # Display AI response in the chat box
        self.chat_box.insert(
            "end",
            f"AI: {answer}\n"
        )

        # Clear the input field after sending
        self.question_entry.delete(
            0,
            "end"
        )

        # Scroll to the latest message
        self.chat_box.see("end")