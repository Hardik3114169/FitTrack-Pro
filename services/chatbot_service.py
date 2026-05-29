import requests


class ChatbotService:

    @staticmethod
    def ask_ai(question):
        
        # prompt that restricts the AI to gym and fitness-related topics
        prompt = f"""
            You are FitTrack Pro AI Assistant.

            You are an expert gym trainer and diet coach.

            Only answer questions related to:

            - Gym
            - Fitness
            - Diet
            - Workout
            - Fat Loss
            - Muscle Gain
            - Strength Training

            Question:
            {question}
            """
        # Send request to the local Ollama API
        response = requests.post(

            "http://localhost:11434/api/generate",

            json={
                "model": "tinyllama",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]