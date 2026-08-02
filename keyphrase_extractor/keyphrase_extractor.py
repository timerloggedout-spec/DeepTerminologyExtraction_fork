# File: 		keyphrase_extractor.py 	v1.0 	09/07/2021
# Author:		German Garcia Garcia	gggsman@gmail.com
# Description:	The following script is an automatic terminology or keyphrase extractor that given a text
#				input returns the text itself with the keywords on it highlighted and a list of them,
#				the model has been trained using the system provided in the following github repository.
# Github:		https://github.com/3Gsman/DeepTerminologyExtraction

import sys
import os

try:
	from flair.models import SequenceTagger
	from flair.data import Sentence
except ImportError as error:
	print("ERROR: 'FLAIR' libray not found, please write the command 'pip3 install flair'. (" + str(error) + ")")
	sys.exit(1)

# Files loading
if not os.path.isfile('model.pt'):
	print("ERROR: 'model.pt' does not exist, please follow the instructions in README.txt to download the model.")
	sys.exit(1)

try:
	with open('input.txt') as f:
		lines = f.readlines()
except FileNotFoundError:
	print("ERROR: 'input.txt' file does not exist. Please create the file in this directory.")
	sys.exit(1)
except OSError as error:
	print("ERROR: 'input.txt' file could not be read: " + str(error))
	sys.exit(1)

if not lines or not lines[0].strip():
	print("ERROR: 'input.txt' file empty. Please intruduce the text in 'input.txt'.")
	sys.exit(1)

try:
	model = SequenceTagger.load('model.pt')
except Exception as error:
	print("ERROR: 'model.pt' could not be loaded: " + type(error).__name__ + ": " + str(error))
	sys.exit(1)

sentence = Sentence(lines[0])

# Tag preddiction
model.predict(sentence)

labeled = sentence.to_tagged_string()

# Output processing
wordList = labeled.split()

keywords = []
temp = None
for i in range(len(wordList)):
	if wordList[i] == "<B-KEY>":
		temp = [wordList[i-1]]
		keywords.append(temp)

	elif wordList[i] == "<I-KEY>":
		if temp is None:
			print("WARNING: found an 'I-KEY' tag without a preceding 'B-KEY' tag, starting a new keyphrase.")
			temp = []
			keywords.append(temp)
		temp.append(wordList[i-1])

str_keyword = []
for item in keywords:
	str_keyword.append(' '.join(item))

str_keyword = list(set(str_keyword))

temp2 = ["ORIGINAL TEXT",lines[0],"","TEXT WITH TAGS",labeled,"","KEYWORDS"]

totxt = temp2 + str_keyword

try:
    with open('output.txt', 'w') as f:
        for item in totxt:
            f.write("%s\n" % item)
except OSError as error:
    print("ERROR: 'output.txt' file could not be written: " + str(error))
    sys.exit(1)

print("__________ Script execution completed __________")