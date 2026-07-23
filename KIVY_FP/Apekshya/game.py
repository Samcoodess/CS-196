import random
import pickle
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, NumericProperty

class GuessTheWord(BoxLayout):
    word = StringProperty('')
    guess = StringProperty('')
    attempts = 6

    def __init__(self, **kwargs):
        super(GuessTheWord, self).__init__(**kwargs)
        self.words = ['apple', 'banana', 'cherry', 'date', 'Berry']
        self.load_game()

    def save_game(self):
        with open('game_state.pickle', 'wb') as f:
            pickle.dump((self.word, self.attempts), f)

    def load_game(self):
        try:
            with open('game_state.pickle', 'rb') as f:
                self.word, self.attempts = pickle.load(f)
        except (OSError, IOError) as e:
            self.word = random.choice(self.words)

    def check_guess(self):
        if self.guess == self.word:
            self.save_game()
            return 'Correct! You won!'
        else:
            self.attempts -= 1
            if self.attempts == 0:
                return 'You lost! The word was ' + self.word

            else:
                self.save_game()
                return 'Incorrect. Try again!'

class Guess(App):
    def build(self):
        return GuessTheWord()

if __name__ == '__main__':
    Guess().run()
