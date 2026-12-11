import random
print('==================')
print('      DeathRoll')
print('==================')

print('Welcome to DeathRoll whats in them pockets?')

player1 = input('enter player 1: ')
player2 = input('enter player 2: ')

print(f'player 1: {player1} VS player 2: {player2}')
print('Let the bet begin!')

play_again = True
while play_again:
    starting_number = 1000
    current_player = player1

    while starting_number > 1:
        print(f"{current_player}'s turn!")
        input(f'{current_player} press enter to roll')
        roll = random.randint(1, starting_number)
        print(f'{current_player} rolled: {roll}')

        if roll == 1:
            print(f'{current_player} lost!')

            if current_player == player1:
                print(f'{player2} wins!')
            else:
                print(f'{player1} wins!')

            break

        starting_number = roll

        if current_player == player1:
            current_player = player2
        else:
            current_player = player1

    answer = input('would you like to roll again?[yes/no]' )

    if answer == 'yes':
        play_again - True
    else:
        play_again = False
