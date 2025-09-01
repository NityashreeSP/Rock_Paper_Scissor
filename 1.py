import random

def get_choices():
    player_choice=input('enter a choice(rock, paper, scisssor): ')
    options=['rock','paper','scissor']
    computer_choice=random.choice(options)
    choices={'player':player_choice, 'computer':computer_choice}
    return choices





def check_win(player, computer):
    print("You chose "+player+" "+" computer chose "+ computer)
    if player==computer:
        return "Its a tie!"
    elif player=='rock':
        if computer=='paper':
            return "paper covers the rock! You lose."
        else:
            return 'rock smaches scissors! You won'
    elif player=='paper':
        if computer=='rock':
            return 'paper covers the rock! You won'
        else:
            return 'scissor cuts the paper! you lose'
    elif player=='scissor':
        if computer=='rock':
            return 'rock smaches scissors! You lose'
        else:
            return 'scissor cuts the paper! you won'
    else:
        return 'You entered wrong word, please try again'
    
choices = get_choices()

print(choices)
p_choice = choices['player']
c_choice = choices['computer']

result = check_win(p_choice,c_choice)
print(result)

    

    

