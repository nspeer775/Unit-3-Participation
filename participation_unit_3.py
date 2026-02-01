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
# Print out 7 generated names and titles

for index in range(0,7):
    chosen_dragon_name: str = dragon_name.pop(random.randint(0, len(dragon_name)-1))
    chosen_dragon_title: str = dragon_title.pop(random.randint(0, len(dragon_title)-1))
    print(f'Your Dragon name is: {chosen_dragon_name} {chosen_dragon_title}.')