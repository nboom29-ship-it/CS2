"""
Name: Nicolás Boom
Description: the game of battleship
Bugs: None known
Date: 11/03/2026
Bonuses: None
Log: Initial version: 11/03/2026
    11/03/2026 10:20: Original version, code doesn't work but the back bone exists
    12/03/2026 10:20: Final version, all code works, bonuses of deciding dimensions and the ships are set lengths and directions like actual ships, randomly placed

"""

import random
import os
import time

def create_boards():
    """
        Description: creates the board with the ships, that the player cannot see
        Uses a while loop and a try-catch, and returns no error.

        Parameters:
        - None

        Returns:
        - ship_board: the created board with the ships
        - hit_board: the created empty board with no ships, the board that the player will see
        - dimension: the dimension the player asks for the boards
    """
    while True:
        try:
            dimension = int(input("What dimension do you want your board to be? Minimum is 6, maximum is 9: "))
            if 6 <= dimension <= 9:
                break
            else:        
                print("Please make your chosen dimension greater than or equal to 5, and less than 9: ")
        except:
            print("Please enter an integer: ")

    ship_board = []
    for _ in range(dimension):
        ship_board.append([" "] * dimension)

    hit_board = []
    for _ in range(dimension):
        hit_board.append([" "] * dimension)

    return ship_board, hit_board, dimension

def get_ship_placements(ship_board, dimension):
    """
        Description: Places the ships of set lengths and directions randomly on the board the player doesn't see
        Uses three for loops, three while loops, and two try-catches, and returns no error.
    
        Parameters:
        - ship_board: the board upon which the ships are to be placed
        - dimension: the dimensions of the ship_board
    
        Returns:
        - ship_board: the board with the ships
    """
    
    done = False
    ship_types = [5, 4, 3, 3, 2]
    blockage = False
    mistake = False

    '''
    run through ships:
        for each ship, find random location
        then spread in a random direction from that location
            if all directions are unavailable, return find new random location

    '''
    original_ship_board = ship_board

    iterations = 0
    for ship in ship_types:       #runs through ships
        while True:                                      
            if iterations == 10000:
                return get_ship_placements(original_ship_board, dimension)

            while True:                                             #finds random starting location for the ship
                row = random.choice(range(dimension))
                col = random.choice(range(dimension))
                if ship_board[row][col] != "S":
                    break
            
            new_directions = list("wasd")
            while True:                                             #makes sure the ship length works
                if done:
                    done = False
                    break
                if len(new_directions) == 0:
                    mistake = True
                    break
                direction = new_directions.pop(random.choice(range(len(new_directions))))
                for space in range(ship):
                    try:
                        if direction == "w":
                            if ship_board[row + space][col] == "S":
                                blockage = True
                                break

                        elif direction == "s":
                            if (row - space) < 0 and ship_board[row - space][col] != "S":
                                blockage = True
                                break

                        elif direction == "d":
                            if ship_board[row][col + space] != "S":
                                blockage = True
                                break

                        elif direction == "a":
                            if (col - space) < 0 and ship_board[row][col - space] != "S":
                                blockage = True
                                break
                    except:
                        break
                if blockage:
                    blockage = False
                    continue

                blockage = False
                for space in range(ship + 1):                           #applies the ships based off of the starting location and the above decided location
                    if space == ship:
                        done = True
                        break
                    try:
                        if direction == "w":
                            if ship_board[row + space][col] != "S":
                                ship_board[row + space][col] = "S"
                            else:
                                blockage = True
                                break

                        elif direction == "s":
                            if (row - space) < 0 and ship_board[row - space][col] != "S":
                                ship_board[row - space][col] = "S"
                            else:
                                blockage = True
                                break

                        elif direction == "d":
                            if ship_board[row][col + space] != "S":
                                ship_board[row][col + space] = "S"
                            else:
                                blockage = True
                                break

                        elif direction == "a":
                            if (col - space) < 0 and ship_board[row][col - space] != "S":
                                ship_board[row][col - space] = "S"
                            else:
                                blockage = True
                                break
                    except:
                        break


            if mistake:
                mistake = False
            else:
                break

    return ship_board

def present_board(board, dimension):
    """
    Description: Prints the board so the users can see it, with a red color for 'H' and a blue color for 'O'
    Uses a for loop and returns no error.

    Parameters:
    - board: the board to be printed
    - dimension: the dimensions of the board

    Returns:
    - None
    """
    red = '\033[31m'
    blue = '\033[34m'               #for colored text
    reset = '\033[0m'

    
    i = 0
    for row in board:               #adds the colors to the "H"'s and "O"'s
        for character in row:
            if character == "H":
                board[int(i / len(row))][i % len(row)] = f"{red}H{reset}"
            elif character == "O":
                board[int(i / len(row))][i % len(row)] = f"{blue}O{reset}"
            i += 1


    numbers = list("123456789")
    printable_board = []

    printable_board.insert(0, list(numbers[:dimension]))

    for row_i in range(len(board)):
        printable_board.append(board[row_i])

    for i in range(len(printable_board)):
        printable_board[i] = [f"{i}"] + printable_board[i] + ["\n"]
        printable_board[i] = " | ".join(printable_board[i])
        printable_board[i] = printable_board[i] + "—"*dimension*4 + "———" + "\n"

    printable_board = "".join(printable_board)
    print(printable_board)

    '''
    board.pop(0)
    for row in board:
        row.pop(len(row) - 1)
        row.pop(0)

    '''

    i = 0
    for row in board:               #removes the colors from the letters, after having printed with the colors
        for character in row:
            if "H" in character:
                board[int(i / len(row))][i % len(row)] = "H"
            elif "O" in character:
                board[int(i / len(row))][i % len(row)] = "O"
            i += 1

def get_shot(ship_board, hit_board):
    """
        Description: Gets the shot of the player, and applies it to the board
        Uses a while loop and a try-catch, and returns no error.
    
        Parameters:
        - ship_board: the board with the ships
        - hit_board: the board the player sees, showing hit or miss
    
        Returns:
        - hit_board: the board that the player sees, with the information of whether the player hit or missed a ship
        - True: the boolean that is returned if the player hit a ship
        - False: the boolean that is returned if the player missed a ship
    """

    while True:
        try:
            move_coords = list(input("Write the coords of your move as a two-digit number like '34'. "))
            move_coords = [int(move_coords[0]) - 1, int(move_coords[1]) - 1]

            if len(move_coords) != 2 or hit_board[move_coords[0]][move_coords[1]] != " " or move_coords[0] == -1 or move_coords[1] == -1:
                print("Invalid Response. Please try again below: ")
            else:
                if ship_board[move_coords[0]][move_coords[1]] == "S":
                    
                    hit_board[move_coords[0]][move_coords[1]] = "H"
                    return hit_board, True
                else:
                    hit_board[move_coords[0]][move_coords[1]] = "O"
                    return hit_board, False
        except (IndexError, ValueError):
            print("Invalid Response. Please try again below: ")

def check_winner(hit_board):
    """
        Description: checks the board for if the player won
        Uses a for loop and returns no error.
    
        Parameters:
        - hit_board: the board the player sees, showing hit or miss, to be checked
    
        Returns:
        - True: the boolean that is returned if the player has won
        - False: the boolean that is returned if the player has not won
    """

    number_hits = 0
    for row in hit_board:
        for square in row:
            if square == "H":
                number_hits += 1

    if number_hits == 17:
        return True
    else:
        return False

def play_again():
    """
        Description: asks the player if they want to play again
        Uses a while loop and returns no error.
    
        Parameters:
        - None
    
        Returns:
        - True: the boolean that is returned if the player wants to keep playing
        - False: the boolean that is returned if the player doesn't want to keep playing
    """

    while True:
        keep_playing = input("Do you want to keep playing? Enter 'yes' or 'no'. ").lower()

        if keep_playing == 'yes':
            return True
        elif keep_playing == 'no':
            return False
        else:
            print("Invalid response. Please try again below: ")


def main():
    input(
'''
Hello sir. This is battleship. The number of turns you have depends on the dimensions of the board you choose below. 
Your goal is to sink the five ships: there is a ship of five squares, four squares, two ships of three squares, and a ship of two squares.
There are also suprise planes that count as single ships. Hitting these counts as hitting part of a ship, even if you don't fully sink the ships.
Good luck!
Hit enter to continue
''')

    while True:
        ship_board, hit_board, dimension = create_boards()
        moves_remaining = dimension*2 + 10

        ship_board = get_ship_placements(ship_board, dimension)

        while moves_remaining != 0:
            os.system("cls")                                #clears the board
            print(f"Moves remaining: {moves_remaining}")
            present_board(hit_board, dimension)
            hit_board, hit = get_shot(ship_board, hit_board)

            if hit:
                print("You hit a ship, good job! ")
            else:
                print("You missed. ")
            time.sleep(1)

            winner = check_winner(hit_board)

            if winner:
                print("You won! Good Job! ")
                break

            moves_remaining -= 1

        if moves_remaining == 0:
            print("You lost. ")

        keep_playing = play_again()

        if keep_playing:
            continue
        else:
            break


main()