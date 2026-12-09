# menu driven retro arcade & high score tracker
# make a saved profile, wager arcade tickets on mini-games, view stats, and save progress to a plain text file


#file specs line
"""
store player data in a text file names arcade_save.txt using a simple key|value line-by-line format
Example:
    PlayerName|Jordan
    Tickets|145
    GamesPlayed|6
    GamesWon|4

"""

# Startup & Profile Loading


"""
When program starts, welcome menu,
1. New Player Card, Prompts for PlayerName and initializes Tickets = 50(welcome bonus), GamesPlayed = 0 and GamesWon = 0
2. Load Player Card: Reads arcadeJ_save.txt and restores the player's name, ticket balnace, games played, and games won
3. Exit


Load Player Card is selected when arcade_save.txt does not exist yet, catch FileNotFoundError, display message "no saved player card was found"(or something similar) and return to welcome menu without crashing



"""

#Main Arcade Menu Loop

"""
Upon login display status banner of player specs, and show 4-option menu:
    Play Guess the Number(Cost: 10 Tickets | Win: 40 Tickets)
    Play Rock-Paper-Scissors(Cost:10 Tickets | Win: 30 Tickets)
    View Player Card & Stats
    Save & Exit Arcade
"""

# Required Features

"""
1;. Mini-Game 1, num guess
2. Mini-Game 2, Roshambo
3. View Player Card & Stats
4. Save & Exit Arcade
"""


#Technical & Code Quality Reqs

"""
Data Structures: Store player stats in a single dictionary
Functions Organize your code into focused functions(not classes dumbass)
Input Validation Reject blank names or names containing '|' Catch non-numeric inputs and out of range coices with try/except without crashing
No Global Variables: Pass the player dictionary into functions as a parmater rathar than using mutable global variables.
Comments & Docstrings: Include a student header block at the top of the file and debrief docstrings on every function
"""

# Sample Program Output

"""
=== NEON PIXEL ARCADE ===
Player: Jordan | Tickets: 50 | Games Played: 0

1. Play Guess the Number (Cost: 10 | Win 40)
2. Play Rock-Paper-Scissors (Cost: 10 | Win 30)
3. View Player Card & Stats
4. Save & Exit Arcade
Select an option 1-4: 2
Tickets Deducted (-10). Choose Rock Paper, or Scissors: rock
Computer chose Scissors! You win +30 tickets! (Balance: 70)
"""
import curses
import random
"""
Import curses is a library giving you some useful methods
stdscr(standard screen) is the main window object representing an entire visible temrinal screen  is a way to run a terminal, you need to install it on windows however
luckily this was coded on linux so I don't need to install it.
Screen output. use stdscr.addstr(y, x, "text") to write strings at specific coordinates
stdscr.clear() to wipe the screen buffer
Updating display call stdscr.refresh()
take ekyboard input using stdscr.getch() to  pauseand wait for a key's integer codes, or stdscr.getkey() to recieve the  key name as a striing
stdscr.getmaxyx() to return a height, width tuple representing the current number of rows and coluj

"""
SAVE_FILE = "arcade_save.txt"
start_items = ["New Player Card", "Load Player Card"]
GAME = ["Rock Paper Scissors", "Guess The Number", "Back"]
MENU_ITEMS = ["Games", "View Player Card & Stats", "Save and Exit"]
PLAYER_MENU = ["New Player", "Existing Player"]
ROSHAMBO = ["Rock", "Paper", "Scissors"]

def draw_start_screen(stdscr, selected, player):
    """Draw the main menu and player banner, called again every time something changes"""
    stdscr.erase() # clears screen buffer (cheaper and flicker-free vs. clear())
    height, width = stdscr.getmaxyx() # terminal size, allows for centering

    title = "Multi Functional Arcade"
    stdscr.addstr(1, max(0, (width - len(title)) // 2), title, curses.A_BOLD)
    """
    curses.A_BOLD renders characters in an extra-bright or bold styling when terminal supports it
   len takes the number of letters in the string for title, and turns it into an integer, 1 is the y coordinate, max takes the largest item in an iterable, basically the whole string within after max centers where the tile will go, then inserts the title, and then maxes the letters bold will come back with curses.A_REVERSE for bright neon colors using curses.init_pair() // have to do some more research on curses before)

   """
    sub_player = f"Player: {player['name']} | Tickets: {player['tickets']} | Games Played: {player['played']}"
    stdscr.addstr(2, max(0, (width - len(sub_player)) // 2), sub_player, curses.A_DIM) # sets where the sub menu should be set with a dimmer font
    for i, item in enumerate(MENU_ITEMS): # starts a for loop using i, item in enumerate
        #enumerate adds a counter to an iterable lets you loop over collections like lists, tuples, or strings
        text = f"  {item}  " #makes a text for item
        x = max(0, (width - len(text)) // 2 ) # sets x to max(0,  (width - len(text__ // 2)
        y = 4 + i * 2 # 2 rows per item so it's not cramped

        if i == selected: #checks if i is selected
            # A_REVERSE swaps foreground/background for a highlight
            stdscr.addstr(y, x, f"> {item} <", curses.A_REVERSE) # highlights selected item
        else: stdscr.addstr(y, x, text) # adds string for x and y, and then sets text for the item chosen

    hint = "Up/Down: move   Enter: select  Q: quit" # adds a hint at the bottom to show how to move selection
    if height > 12: # checks if heihgt is less than 12
        stdscr.addstr(height - 2, max(0, (width - len(hint)) // 2), hint, curses.A_DIM) # if height is less than 12, sets where hint should go // sets it at the bottom
    stdscr.refresh() #push buffer to screen


def show_message(stdscr, lines): #defines show message
    """Show a list of text lines and wait for a key press"""
    stdscr.erase() # erases screen
    for i, line in enumerate(lines): # for loop for lines in enumerate
        stdscr.addstr(2 + i, 4, line) # addstr at a point of 2+i for y, 4 for x, and the txt is line
    stdscr.addstr(4 + len(lines), 4, "Press any key to go back...", curses.A_DIM) # adds a string at a point with text for going back
    stdscr.refresh() # refresh draws only modified portions
    stdscr.getch() # waits for keypress
def choose_player(stdscr, current):
    """Let the user pick New Player or Existing Player and return the choice"""
    selected = PLAYER_MENU.index(current)
    while True:
        stdscr.erase()
        stdscr.addstr(2, 4, "Please create a new player ID or use an existing player ID:", curses.A_BOLD)
        for i, player_select in enumerate(PLAYER_MENU):
            attr = curses.A_REVERSE if i == selected else curses.A_NORMAL
            stdscr.addstr(4 + i, 6, f"  {player_select}  ", attr)
        stdscr.refresh()

        key = stdscr.getch()
        if key in (curses.KEY_UP, ord("w")):
            selected = (selected - 1) % len(PLAYER_MENU)
        elif key in (curses.KEY_DOWN, ord("s")):
            selected = (selected + 1) % len(PLAYER_MENU)
        elif key in (curses.KEY_ENTER, 10, 13):
            return PLAYER_MENU[selected]
def get_player_id(stdscr):
    stdscr.erase()
    stdscr.addstr(2, 4, "Enter Your Player Name:")
    stdscr.refresh

    curses.echo()
    curses.curs_set(1)

    player_id = stdscr.getstr(2, 26, 20).decode().strip() #waits for user input, numbers choose where the text wwill be written on the terminal getstr returns as bytes so converts bytes into python string removes whitespace

    curses.noecho()
    curses.curs_set(0)

    return player_id
def roshambo(stdscr, player):
    stdscr.addstr(2, 4, "Welcome to Rock, Paper, Scissors!!!")
    botshambo = random.choice(["Rock", "Paper", "Scissors"])
    selected = 0
    while True:
        stdscr.erase()
        stdscr.addstr(2, 4, "Rock Paper Scissors: ", curses.A_BOLD)
        for i, rock_paper_scissors in enumerate(ROSHAMBO):
            attr = curses.A_REVERSE if i == selected else curses.A_NORMAL
            stdscr.addstr(4 + i, 6, f"  {rock_paper_scissors}  ", attr)
        stdscr.refresh()
        key = stdscr.getch()
        if key in (curses.KEY_UP, ord("w")):
            selected = (selected - 1) % len(ROSHAMBO)
        elif key in (curses.KEY_DOWN, ord("s")):
            selected = (selected + 1) % len(ROSHAMBO)
        elif key in (curses.KEY_ENTER, 10, 13):
            choice =  ROSHAMBO[selected]
            break
    if choice == botshambo:
        result = "You Tied!"
    elif (choice == "Rock" and botshambo == "Scissors") or \
            (choice == "Paper" and botshambo == "Rock")  or \
            (choice == "Scissors" and botshambo == "Paper"):
                result = "You Won!!!"
                player["won"] += 1
                player["tickets"] += 30
    else:
        result = "You lost"
    show_message(stdscr, [
        f"You Chose {choice}.",
        f"Your opponent chose {botshambo}.",
        result,
        f"Tickets: {player['tickets']}"
    ])
DIFFICULTY = ["Easy | 1-50", "Medium | 1-100", "Hard | 1-200"]
RANGES = {"Easy | 1-50": (1, 50, 8),
          "Medium | 1-100": (1, 100, 9),
          "Hard | 1-200": (1, 200, 10)}

def choose_difficulty(stdscr):
    """Let the user pick a difficulty and return its (low, high) range"""
    selected = 0
    while True:
        stdscr.erase()
        stdscr.addstr(2, 4, "Pick a difficulty:", curses.A_BOLD)
        for i, level in enumerate(DIFFICULTY):
            attr = curses.A_REVERSE if i == selected else curses.A_NORMAL
            stdscr.addstr(4 + i, 6, f" {level} ", attr)
        stdscr.refresh()

        key = stdscr.getch()
        if key in (curses.KEY_UP, ord("w")):
            selected = (selected - 1) % len(DIFFICULTY)
        elif key in (curses.KEY_DOWN, ord("s")):
            selected = (selected + 1) % len(DIFFICULTY)
        elif key in (curses.KEY_ENTER, 10, 13):
            return RANGES[DIFFICULTY[selected]]


def guess(stdscr, player):
    """Play Guess the Number: pick a range, then guess until correct"""
    low, high, guesses_left = choose_difficulty(stdscr)
    secret = random.randint(low, high)
    player["played"] += 1
    message = ""

    while guesses_left > 0:
        stdscr.erase()
        prompt = f"Enter a number between {low} and {high} ({guesses_left} guesses left): "
        stdscr.addstr(2, 4, prompt)
        if message:
            stdscr.addstr(4, 4, message)
        stdscr.refresh()

        curses.echo()
        curses.curs_set(1)
        raw = stdscr.getstr(2, 4 + len(prompt), 10).decode().strip()
        curses.noecho()
        curses.curs_set(0)

        try:
            number = int(raw)
        except ValueError:
            message = "Numbers only, please."
            continue
        if not low <= number <= high:
            message = f"Out of range ({low}-{high})."
            continue


        guesses_left -= 1
        

        if number == secret:
            player["won"] += 1
            player["tickets"] += 40
            show_message(stdscr, ["You got it!!!", f"Tickets: {player['tickets']}"])
            return
        message = "Too low, try again." if number < secret else "Too high, try again."
    show_message(stdscr, [f"Out of guesses! The nuber was {secret}.",
	    f"Tickets: {player['tickets']}"])
def choose_game(stdscr, current, player): #game select
    """Let the user pick a game from the GAME list and return the choice"""
    selected = GAME.index(current) # takes the index of GAME and then shows what is selected
    while True: # while loop
        
        stdscr.erase() #erase clears the main window
        stdscr.addstr(2, 4, "Pick a game:", curses.A_BOLD) # addstr saying pick a game in the sub menu, text font style is bold, I wwant to change it but idk what the best option, will come back later
        for i, game_choice in enumerate(GAME): # for loop for game_choice using GAME and enumerate
            attr = curses.A_REVERSE if i == selected else curses.A_NORMAL # sets variable called attr which is A_REVERSE(attribute constant swaps text color and background color) depending on what is selected, if not everything else is normal
            stdscr.addstr(4 + i, 6, f" {game_choice} ", attr) # addstring for game_choice
        stdscr.refresh() #refresh

        key = stdscr.getch() # sets variable for key, checks if a key is pressed
        if key in (curses.KEY_UP, ord("w")): # checks if key is KEY_UP
            selected = (selected - 1) % len(GAME) # if so goes up in the sub list
        elif key in (curses.KEY_DOWN, ord("s")): # chekcs if key down is pressed
            selected = (selected + 1) % len(GAME) # if it is selected goes dowwn
        elif key in (curses.KEY_ENTER, 10, 13): # checks if enter is pressed, 10, 13 are ascii integer code for line feel \n and carriage return \r it's what is sent when you press return on most terminals
            choice = GAME[selected] # selects game
            if choice == "Rock Paper Scissors":
                player["tickets"] = int(player["tickets"]) - 10
                return choice
            elif choice == "Guess The Number":
                player["tickets"] = int(player["tickets"]) - 10
                return choice
def default_player_card(stdscr):
    """Ask for a valid player name and return a new player dict with the default values"""
    message = "" # checks message
    while True: #while loop
        stdscr.erase() # erace
        stdscr.addstr(2, 4, "Please enter a player name: ")#ask for player name
        if message:
            stdscr.addstr(4, 4, message)#outputs message
        stdscr.refresh() #refresh
        curses.echo() # show what is typed
        curses.curs_set(1) #curs_set is a way to set the cursor, in this case the cursor is set to normal
        player_name = stdscr.getstr(2, 32, 20).decode().strip() # strip removes spaces on both ends
        curses.noecho() #noecho
        curses.curs_set(0) #no cursor
        if not player_name or "|" in player_name: # reject blank names and names with |
            message = "Name can't be blank or contain '|'. #outputs to inform them they can't use a name "
            continue #continues the loop
        return {
            "name": player_name,
            "tickets": 50,
            "played": 0,
            "won": 0,
        } #return updates the values

def save_players(players): 
    """Write the player dict to SAVE_FILE as key|value lines"""
    with open(SAVE_FILE, "w") as save_file: 
        for player_id, player in players.items():
            save_file.write(f"[{player_id}]\n")
        
            save_file.write(f"Tickets|{player['tickets']}\n")
            save_file.write(f"GamesPlayed|{player['played']}\n")
            save_file.write(f"GamesWon|{player['won']}\n")

def load_players():
    """Return the saved player dict, or None if there is no usable save file"""
    keys = {"PlayerName": "name", "Tickets": "tickets",
            "GamesPlayed": "played", "GamesWon": "won"} #accesses keys
    players = {} #allows player to be changed
    current_player = None
    try:
        with open(SAVE_FILE, "r") as save_file: #opens SAVE_FILE

            for line in save_file:
                line = line.strip()

                if not line:
                    continue

                if line.startswith("[") and line.endswith("]"):
                    current_player = line[1:-1]

                    players[current_player] = {
                            "name": current_player,
                            "tickets": 50,
                            "played": 0,
                            "won": 0
                    }       
                elif current_player is not None:
                    key, _, value = line.strip().partition("|") #key gets the text, _ throwable variable catches | so you can ignore it, value gets text after the pipe
                    if key == "Tickets":
                        players[current_player]["tickets"] = int(value)

                    elif key == "GamesPlayed":
                        players[current_player]["played"] = int(value)

                    elif key == "GamesWon":
                        players[current_player]["won"] = int(value)
                
    except FileNotFoundError: #if file doesn't exist returns none
        return {}
    except ValueError: # a number in the file was not a number
        return {}
    
    return players #outputs player to be the loaded set

def start_run(stdscr): #this is the starting load screen, to ask if you have a player ID already
    """Ask for a new or existing player and return the player dict"""
    curses.curs_set(0) #no cursor
    players = load_players()
    while True:
        choice = choose_player(stdscr, "Existing Player")#sets choice to automatically be at Existing Player

        if choice == "New Player": #if choice is new player
            player = default_player_card(stdscr) #runs default_player_card()
            player_id = player["name"]#runs save_players(player)
            if player_id in players:
                show_message(stdscr, ["That Player Id Already Exists."])
                continue
            players[player_id] = player
            save_players(players)
            return player, players
        elif choice == "Existing Player":
           player_id = get_player_id(stdscr)
           if player_id in players:
               return players[player_id], players

           show_message(stdscr, ["No matching player ID was found."])
           
def player_output(stdscr, player): 
    if player["played"] > 0:
        win_rate = f"{player['won'] / player['played'] * 100:.0f}%" #:.0f}% formats it as a float, 0 means 0 digits after decimal to round as whole num, % outputs as %
    else:
        wwin_rate = "N/A"


    show_message(stdscr, [
        "=== PLAYER CARD ===",
        f"Your Name is {player['name']}",
        f"You have Played {player['played']}",
        f"You have Won {player['won']}",
        f"You have {player['tickets']} Tickets"
        ])
def run(stdscr, player, players):
    """main loop curse.wrapper() hands us stdscr and cleans on exit"""
    curses.curs_set(0) # hide blinking cursor
    selected = 0 # sets selected to 0
    game_select = "Rock Paper Scissors" # sets game select to automatically be at Rock Paper Scissors

    while True: # wwhile loop
        draw_start_screen(stdscr, selected, player) #draws start screen
        key = stdscr.getch() # blocks until a key is pressed

        if key in (curses.KEY_UP, ord("w")): #if the up arrow is pressed
            selected = (selected - 1) % len(MENU_ITEMS) # % wraps top -> bottom
        elif key in (curses.KEY_DOWN, ord("s")): #if the down arrow is pressed
            selected = (selected + 1) % len(MENU_ITEMS) # % wraps bottom -> top
        elif key in (curses.KEY_ENTER, 10, 13): # Enter shows up as 10 or 13
            choice = MENU_ITEMS[selected] # enter is selected, accesses MENU ITEMS and then shows what's selected

            if choice == "Games": #if choice is games
                game_select = choose_game(stdscr, game_select, player) # accesses submenu
                if game_select == "Rock Paper Scissors":
                    roshambo(stdscr, player)
                elif game_select == "Guess The Number":
                    guess(stdscr, player)
            elif choice == "Save and Exit": #save and quit quits the menu
                break
            elif choice == "View Player Card & Stats":
                player_output(stdscr, player)
        elif key in (ord("q"), ord("Q")): #checks if q is pressed
            break #breaks out
        #curses.KEY_RESIZE fires when windo is resized; the loop
        # redraws, so the menu recenters itself automatically
    save_players(players) # save before leaving
def main(stdscr): #main
    """Pick a player, then run the arcade"""
    player, players = start_run(stdscr) #player is set to start_run runs start_run()
    run(stdscr, player, players) #run is called
if __name__ == "__main__": #check if file is run directly as the main program or imorted as module into another file
    curses.wrapper(main) #safely initializes a terminal application, then restores the terminal to normal state when finished
    print("Thanks for playing!") #outputs thanks for playing
