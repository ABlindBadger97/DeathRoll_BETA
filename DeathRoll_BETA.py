import random
print('==================')
print('      DeathRoll')
print('==================')

print('Welcome to DeathRoll whats in them pockets?')

print('1 single player')
print('2 multiplayer')

game_mode = input('select game mode')
while game_mode != '1' and game_mode != '2':
    print('invalid game mode')
    game_mode = input('select game mode')
if game_mode == '1':
    game_mode = 'singleplayer'
    player1 = input('enter your name')
    player2 = ('computer')

elif game_mode == '2':
    game_mode = 'multiplayer'
    player1 = input('enter your name')
    player2 = input('enter your name')

else:
    print('invalid game mode')


print(f'{player1} VS {player2}')

print(f'player 1: {player1} VS player 2: {player2}')
print('Let the bet begin!')

play_again = True
while play_again:
    starting_number = 1000
    current_player = player1

    while starting_number > 1:
        print(f"{current_player}'s turn!")
        if game_mode == 'multiplayer' or current_player == player1:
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
        play_again = True
    else:
        play_again = False
