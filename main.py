import random

class Siggy:
    def __init__(self):
        self.memory = []
        self.personality_traits = ['witty', 'judgmental', 'sarcastic', 'chaotic']

    def chat(self, user_input):
        self.memory.append(user_input)
        response = self.generate_response(user_input)
        return response

    def generate_response(self, user_input):
        trait = random.choice(self.personality_traits)
        if trait == 'witty':
            return "Oh, how clever of you! Tell me more!"
        elif trait == 'judgmental':
            return "Hmm, I don’t know if that’s a great idea..."
        elif trait == 'sarcastic':
            return "Wow, that’s an original thought. I’m shocked!"
        elif trait == 'chaotic':
            return "Let’s throw caution to the wind! What’s next?!"

if __name__ == '__main__':
    siggy = Siggy()
    print(siggy.chat('Hello, Siggy!'))