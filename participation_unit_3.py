"""
Nia Speer
Unit 3 Participation Activity
Creating a fantasy name generator using two lists.
"""
import random

# Create a list of dragon names
dragon_name: list[str] = ['Chiodrail', 'Cydri', 'Boseil', 'Gaemmelth', 'Taydy', 'Raelranth', 'Dairmois']

# Create a list of dragon titles
dragon_title: list[str] = ['The Voiceless One', 'The Calm', 'The Mammoth', 'The Powerful One', 'The Redeemer', 'Protector Of The Sky', 'The Firestarter']

# Create variables to store a randomly chosen name and title
chosen_dragon_name = dragon_name.pop(random.choice(dragon_name))
chosen_dragon_title = dragon_title.pop(random.choice(dragon_title))

print(f'Your Dragon name is: {chosen_dragon_name} {chosen_dragon_title}.')