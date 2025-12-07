
import random
words = ['python', 'iphone', 'computer', 'apple', 'game']
word = random.choice(words)
hidden = ['_']*len(word)
guess = len(word)-1
center_index = len(word)//2
hidden[center_index] = word[center_index]
hidden[-1] = word[-1]
print('GUESS THE WORD')
while guess > 0 and '_' in hidden:
    print('word:', ' '.join(hidden))
    print('Guesses left:', guess)

    letter = input('Guess a letter: ').lower()
    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                hidden[i] = letter
        print('Correct!')
    else:
        guess -= 1
        print('Oops! Wrong Guess, Try again')
if '_' not in hidden:
    print('You Won !! the word was', word)
else:
    print('You Lost !! the word was', word)