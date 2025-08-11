"""
program: doctor.py
Chapter 5 Case Study (136 - 139)
8/7/2025

Application that simulates a therapy session by modifying user input.
"""

import random

# Global variables of list objects with data that all functions can share
hedges = ("Please, tell me more...", "Many of my patients tell me the same thing.", "Please, continue.", "Go on, go on....", "You don't say...", "That's interesting...")

qualifiers = ("Why do you say that ", "You seem to think that ", "Can you explain why ")

replacements = {"I":"you", "me":"you", "my":"your", "we":"you", "us":"you", "mine":"yours", "am":"are", "are":"am"}

# Definition of the reply() function
def reply(sentence):
	"""Builds and returns a reply to the sentence passed to this function."""
	probability = random.randint(1, 4)
	if probability == 1:
		return random.choice(hedges)
	else:
		return random.choice(qualifiers) + changePerson(sentence)

# Definiton of the changePerson() function
def changePerson(sentence):
	"""Replaces first-person words with second-person words"""
	words = sentence.split()
	replyWords = []
	for word in words:
		replyWords.append(replacements.get(word, word))
	return " ".join(replyWords)

# Definition of the main() function
def main():
	"""Handles the interaction between patient and doctor."""
	print("Good day, I hope you are well today.")
	print("What can I do for you?")
	while True:
		sentence = input("\nEnter your response or type QUIT to exit >> ")
		if sentence.upper().strip() == "QUIT":
			input("Have a great day! Press ENTER to exit this program >>")
			break
		else:
			print(reply(sentence))

# Global call to main() for program entry
if __name__ == '__main__':
main()