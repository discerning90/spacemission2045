
import textwrap

from datetime import datetime

import os

import requests

import openai

openai.api_key = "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"

DEEPSEEK_API_KEY = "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"

MODEL_URL = "https://openrouter.ai/api/v1/chat/completions"

def print_paragraph(paragraph):
    wrapped_text = textwrap.fill(paragraph, width=90)  # Adjust the width as needed
    print(wrapped_text)

import json

import re

ai_response_counters = {}

use_ai = True

visited = {}

conversation_history = []

from PIL import Image

import subprocess

def reset_conversation_history():
    """Reset the conversation history."""
    global conversation_history
    conversation_history = []

torch_active = False

phaser_setting = 1

energy = 0

round_count = 0

elixer_active = False

duel_completed = False

player_violent = 0

raft_inflated = False

tarp_attached = False

time_reversed = False

know_new_harmony = False

reversal_distortion = 0

reversal_start_time = 0

stored_reversal_start_time = 0

mars_visited = False

earth_visited = False

prison_visited = False

infected = False

venus_visited = False

console_exploded = False

garage_door_open = False

killed_self = False 

tracked_wallet = []

total_damage_taken = 0

prison_lost_weapons = []

prison_lost_backpack_items = []

prison_lost_tunic_items = []

prison_lost_head_items = []

prison_lost_chest_items = []

guard_gone = False

SAVE_FILE = "savegame.json"

def inflate_raft():
    global raft_inflated
    raft_inflated = True

def use_clay():
    if "Clay" in inventory["backpack"]:
        inventory["backpack"].remove("Clay")

def use_vial():
    if "Vial" in inventory["backpack"]:
        inventory["backpack"].remove("Vial")

def give_medical_kit():
    if "Medical Kit" in inventory["backpack"]:
        inventory["backpack"].remove("Medical Kit")

def attach_tarp():
    global tarp_attached
    if tarp_attached == False:
        inventory["backpack"].remove("Tarp")
        tarp_attached = True

def give_spirits():
    inventory["backpack"].remove("Spirits")

def apply_infection_penalty():
    """If infected, reduce player's endurance by 2 each room change."""
    global infected

    if infected:
        stats["current_endurance"] -= 2
        print("You feel your infection worsening...")

        # Clamp to 0 and check for death
        if stats["current_endurance"] <= 0:
            stats["current_endurance"] = 0
            print("Your body succumbs to the infection...")
            input("Press Enter to continue.")
            display_image("dead.png")
            exit()

def set_phaser_stun():
    """Sets the Phaser to Stun mode (1) if the player has a Phaser."""
    global phaser_setting
    if "Phaser" in inventory["hands"]:
        phaser_setting = 1
        print("Phaser set to STUN mode.")
    else:
        print("You don't have a Phaser to set.")

def set_phaser_medium():
    """Sets the Phaser to Medium mode (2) if the player has a Phaser."""
    global phaser_setting
    if "Phaser" in inventory["hands"]:
        phaser_setting = 2
        print("Phaser set to MEDIUM mode.")
    else:
        print("You don't have a Phaser to set.")

def set_phaser_kill():
    """Sets the Phaser to Kill mode (3) if the player has a Phaser."""
    global phaser_setting
    if "Phaser" in inventory["hands"]:
        phaser_setting = 3
        print("Phaser set to KILL mode.")
    else:
        print("You don't have a Phaser to set.")

torch_duration = 0

alether_effect_counter = 0

combat_results_table = {
    "ratio_-11_or_less": {
        1: (0, 99), 2: (0, 99), 3: (0, 8), 4: (0, 8), 5: (1, 7),
        6: (2, 6), 7: (3, 5), 8: (4, 4), 9: (5, 3), 0: (6, 0)
    },
    "ratio_-10_to_-9": {
        1: (0, 99), 2: (0, 8), 3: (0, 7), 4: (1, 7), 5: (2, 6),
        6: (3, 6), 7: (4, 5), 8: (5, 4), 9: (6, 3), 0: (7, 0)
    },
    "ratio_-8_to_-7": {
        1: (0, 8), 2: (0, 7), 3: (1, 6), 4: (2, 6), 5: (3, 5),
        6: (4, 5), 7: (5, 4), 8: (6, 3), 9: (7, 2), 0: (8, 0)
    },
    "ratio_-6_to_-5": {
        1: (0, 6), 2: (1, 6), 3: (2, 5), 4: (3, 5), 5: (4, 4),
        6: (5, 4), 7: (6, 3), 8: (7, 2), 9: (8, 0), 0: (9, 0)
    },
    "ratio_-4_to_-3": {
        1: (1, 6), 2: (2, 5), 3: (3, 5), 4: (4, 4), 5: (5, 4),
        6: (6, 3), 7: (7, 2), 8: (8, 1), 9: (9, 0), 0: (10, 0)
    },
    "ratio_-2_to_-1": {
        1: (2, 5), 2: (3, 5), 3: (4, 4), 4: (5, 4), 5: (6, 3),
        6: (7, 2), 7: (8, 2), 8: (9, 1), 9: (10, 0), 0: (11, 0)
    },
    "ratio_0": {
        1: (3, 5), 2: (4, 4), 3: (5, 4), 4: (6, 3), 5: (7, 2),
        6: (8, 2), 7: (9, 1), 8: (10, 0), 9: (11, 0), 0: (12, 0)
    },
    "ratio_1_to_2": {
        1: (4, 5), 2: (5, 4), 3: (6, 3), 4: (7, 2), 5: (8, 2),
        6: (9, 2), 7: (10, 1), 8: (11, 0), 9: (12, 0), 0: (14, 0)
    },
    "ratio_3_to_4": {
        1: (5, 4), 2: (6, 3), 3: (7, 3), 4: (8, 2), 5: (9, 2),
        6: (10, 2), 7: (11, 1), 8: (12, 0), 9: (14, 0), 0: (16, 0)
    },
    "ratio_5_to_6": {
        1: (6, 4), 2: (7, 3), 3: (8, 3), 4: (9, 2), 5: (10, 2),
        6: (11, 1), 7: (12, 0), 8: (14, 0), 9: (16, 0), 0: (18, 0)
    },
    "ratio_7_to_8": {
        1: (7, 4), 2: (8, 3), 3: (9, 2), 4: (10, 2), 5: (11, 2),
        6: (12, 1), 7: (14, 0), 8: (16, 0), 9: (18, 0), 0: (99, 0)
    },
    "ratio_9_to_10": {
        1: (8, 3), 2: (9, 3), 3: (10, 2), 4: (11, 2), 5: (12, 2),
        6: (14, 1), 7: (16, 0), 8: (18, 0), 9: (99, 0), 0: (99, 0)
    },
    "ratio_11_or_more": {
        1: (9, 3), 2: (10, 2), 3: (11, 2), 4: (12, 2), 5: (14, 1),
        6: (16, 1), 7: (18, 0), 8: (99, 0), 9: (99, 0), 0: (99, 0)
    }
}

BACKPACK_LIMIT = 8
HANDS_LIMIT = 2
WALLET_LIMIT = 999999
HEAD_LIMIT = 1
CHEST_LIMIT = 1

stats = {
    "Endurance": 0,
    "Combat Skill": 0,
    "Melee": None,  # Placeholder for Weaponskill
    "max_endurance": 0,
    "current_endurance": 0,
    "hunger_counter": 0
}

stored_combat_skill = 0
stored_endurance = 0

inventory = {
    "backpack": [],  # Start with 2 default items
    "head": [],  # Always worn
    "chest": [],
    "hands": ["Wrench"],  # Start with one weapon
    "wallet": {"Dollars": 0},  # Start with 0 dollars crowns
    "tunic": ["Watch"]
}

available_items = {
    "Sword": "hands",
    "Helmet": "head",
    "Two Meals": "backpack",
    "Chainmail Waistcoat": "chest",
    "Mace": "hands",
    "Healing Potion": "backpack",
    "Quarterstaff": "hands",
    "Spear": "hands",
    "12 dollars": "wallet",
    "Broadsword": "hands"
}

def display_image(image_path):
    """Display an image in the game."""
    if os.path.exists(image_path):
        img = Image.open(image_path)
        img.show()  # Opens the image using the default image viewer
    else:
        print(f"Image not found: {image_path}")

def save_game(current_room):
    """Save the player's current state to a file."""
    player_state = {
        "current_room": current_room,  # Now passed as an argument
        "ai_response_counters": ai_response_counters,
        "prison_lost_weapons": prison_lost_weapons,
        "prison_lost_backpack_items": prison_lost_backpack_items,
        "prison_lost_chest_items": prison_lost_chest_items,
        "prison_lost_head_items": prison_lost_head_items,
        "prison_lost_tunic_items": prison_lost_tunic_items,
        "visited": {str(k): v for k, v in visited.items()},
        "stats": {
            "Combat Skill": stats["Combat Skill"],
            "Melee": stats["Melee"],
            "max_endurance": stats["max_endurance"],
            "current_endurance": stats["current_endurance"],
            "hunger_counter": stats["hunger_counter"],
            "Selected Skills": stats["Selected Skills"]
        },
        "inventory": {
            "backpack": inventory["backpack"],
            "hands": inventory["hands"],
            "chest": inventory["chest"],
            "head": inventory["head"],
            "tunic": inventory["tunic"],
            "wallet": {
                "Dollars": inventory["wallet"]["Dollars"]
            }
        },
        "torch_active": torch_active,
        "stored_reversal_start_time": stored_reversal_start_time,
        
        "infected": infected,
        "prison_visited": prison_visited,
        "phaser_setting": phaser_setting,
        "elixer_active": elixer_active,
        "time_reversed": time_reversed,
        "mars_visited": mars_visited,
        "venus_visited": venus_visited,
        "earth_visited": earth_visited,
        "stored_combat_skill": stored_combat_skill,
        "stored_endurance": stored_endurance,
        "torch_duration": torch_duration,
        "alether_effect_counter": alether_effect_counter,
        "console_exploded": console_exploded,
        "energy": energy,
        "guard_gone": guard_gone,
        "garage_door_open": garage_door_open,
        "duel_completed": duel_completed,
        "player_violent": player_violent,
        "know_new_harmony": know_new_harmony,
        "killed_self": killed_self,
        "tracked_wallet": tracked_wallet
    }

    try:
        with open(SAVE_FILE, "w") as file:
            json.dump(player_state, file, indent=4)
        print("Game saved successfully!")
    except Exception as e:
        print(f"Error saving game: {e}")

def load_game():
    """Load the saved game state and restore variables."""
    global ai_response_counters, visited, stats, inventory, energy
    global torch_active, time_reversed, mars_visited, venus_visited, earth_visited
    global torch_duration, alether_effect_counter
    global elixer_active, phaser_setting, console_exploded, garage_door_open
    global prison_lost_weapons, prison_lost_backpack_items, prison_lost_tunic_items, prison_lost_head_items, prison_lost_chest_items, guard_gone, infected
    global reversal_distortion
    global killed_self
    global know_new_harmony
    if not os.path.exists(SAVE_FILE):
        print("No saved game found.")
        return None  # No saved game to load

    try:
        with open(SAVE_FILE, "r") as file:
            loaded_state = json.load(file)

        # Restore stats
        stats["Combat Skill"] = loaded_state["stats"]["Combat Skill"]
        stats["Melee"] = loaded_state["stats"]["Melee"]
        stats["max_endurance"] = loaded_state["stats"]["max_endurance"]
        stats["current_endurance"] = loaded_state["stats"]["current_endurance"]
        stats["hunger_counter"] = loaded_state["stats"]["hunger_counter"]
        stats["Selected Skills"] = loaded_state["stats"]["Selected Skills"]

        # Restore inventory
        inventory["backpack"] = loaded_state["inventory"]["backpack"]
        inventory["hands"] = loaded_state["inventory"]["hands"]
        inventory["chest"] = loaded_state["inventory"]["chest"]
        inventory["head"] = loaded_state["inventory"]["head"]
        inventory["tunic"] = loaded_state["inventory"]["tunic"]
        inventory["wallet"]["Dollars"] = loaded_state["inventory"]["wallet"]["Dollars"]

        # Restore global flags and counters
        torch_active = loaded_state["torch_active"]
        elixer_active = loaded_state["elixer_active"]
        phaser_setting = loaded_state["phaser_setting"]
        time_reversed = loaded_state["time_reversed"]
        mars_visited = loaded_state["mars_visited"]
        earth_visited = loaded_state["earth_visited"]
        venus_visited = loaded_state["venus_visited"]
        torch_duration = loaded_state["torch_duration"]
        stored_reversal_start_time = loaded_state["stored_reversal_start_time"]
        
        energy = loaded_state["energy"]
        alether_effect_counter = loaded_state["alether_effect_counter"]
        current_room = loaded_state["current_room"]
        console_exploded = loaded_state["console_exploded"]
        visited = {int(k): v for k, v in loaded_state["visited"].items()}
        ai_response_counters = {int(k): v for k, v in loaded_state["ai_response_counters"].items()}
        prison_lost_backpack_items = loaded_state["prison_lost_backpack_items"]
        prison_lost_weapons = loaded_state["prison_lost_weapons"]
        prison_lost_chest_items = loaded_state["prison_lost_chest_items"]
        prison_lost_head_items = loaded_state["prison_lost_head_items"]
        prison_lost_tunic_items = loaded_state["prison_lost_tunic_items"]
        prison_visited = loaded_state["prison_visited"]
        guard_gone = loaded_state["guard_gone"]
        garage_door_open = loaded_state["garage_door_open"]
        infected = loaded_state["infected"]
        killed_self = loaded_state["killed_self"]
        know_new_harmony = loaded_state["know_new_harmony"]
        tracked_wallet = loaded_state["tracked_wallet"]
        duel_completed = loaded_state["duel_completed"]
        player_violent = loaded_state["player_violent"]

        rooms["448"]["dropped_items"].extend(
        prison_lost_weapons +
        prison_lost_backpack_items +
        prison_lost_head_items +
        prison_lost_chest_items
        )

        rooms["626"]["dropped_items"].extend(
        prison_lost_weapons +
        prison_lost_backpack_items +
        prison_lost_head_items +
        prison_lost_chest_items
        
        )
        
        print("Game loaded successfully!")
        
        return current_room  # Return the room so play_game() can use it

    except Exception as e:
        print(f"Error loading game: {e}")
        return None

def use_silver_egg(current_room):
    """Allow the player to save or load the game if they have the Silver Egg."""
    if "Silver Egg" not in inventory["tunic"]:
        print("You must procure a special alien artifact in order to save your game.")
        return

    choice = input("Do you want to save your game? ").strip().lower()
    
    if choice == "yes":
        save_game(current_room)
    
    elif choice == "no":
        print("Cancelled.")
    else:
        print("Invalid choice.")

def use_zosma_drone():
    global elixer_active
    if "Zosma Drone" not in inventory["tunic"]:
        print("You do not have a Zosma Drone.")
        return

    if not elixer_active:
        print_paragraph("You gently curl your fingers partway around the insect drone. For some reason, you cannot get it to fly off of you.")
        return

    print_paragraph("You can feel the drone responding to your will.")

def use_obsidian_egg():
    open_obsidian_egg()

def open_obsidian_egg():
    global reversal_distortion
    global time_reversed
    global reversal_start_time
    """Attempt to open the Obsidian Egg based on the time."""
    # Check all inventory categories
    formatted_time = ""
    current_hour = 0
    current_minute = 0
    has_egg = (
        "Obsidian Egg" in inventory["tunic"]
    )
    
    if not has_egg:
        print("You don't have the Obsidian Egg.")
        return

    # Get current time
    if reversal_distortion != 0:
        current_time = datetime.now() - reversal_distortion  # Get the real-world current time         
    else:
        current_time = datetime.now() 
    if time_reversed and reversal_start_time:
            # Calculate time elapsed since entering the room
        time_difference = current_time - reversal_start_time  # timedelta object

            # Subtract this difference from the original time
        reversed_time = reversal_start_time - time_difference

            # Format the reversed time
        formatted_time = reversed_time.strftime("%I:%M %p").lstrip("0")
        
    
    elif reversal_distortion != 0:
        now = datetime.now() - reversal_distortion
        current_hour = now.hour
        current_minute = now.minute
    else:
        now = datetime.now()
        current_hour = now.hour
        current_minute = now.minute

    if current_hour in [1, 13] and current_minute == 48:
        # Success
        print("You can feel the shell crack under your thumbnail. A second later you feel something crawling up the palm of your hand.")
        
        # Remove the Obsidian Egg from all possible locations
        for category in ["backpack", "hands", "chest", "head", "tunic"]:
            if "Obsidian Egg" in inventory[category]:
                inventory[category].remove("Obsidian Egg")
        
        # Add the Zosma Drone to backpack
        inventory["tunic"].append("Zosma Drone")
        print("You have acquired the Zosma Drone!")
    elif formatted_time == "1:48 AM" or formatted_time == "1:48 PM":
        # Success
        print("You can feel the shell crack under your thumbnail. A second later you feel something crawling up the palm of your hand.")
        
        # Remove the Obsidian Egg from all possible locations
        for category in ["backpack", "hands", "chest", "head", "tunic"]:
            if "Obsidian Egg" in inventory[category]:
                inventory[category].remove("Obsidian Egg")
        
        # Add the Zosma Drone to backpack
        inventory["tunic"].append("Zosma Drone")
        print("You have acquired the Zosma Drone!")
    else:
        print("The shell is as hard as diamond.")

def use_energy_cell():
    """Uses an energy cell to restore energy to 100 if the player has one in their backpack."""
    global energy

    if "Energy Cell" in inventory["backpack"] and "Phaser" in inventory["hands"]:
        inventory["backpack"].remove("Energy Cell")  # Remove the energy cell from inventory
        energy = 100  # Set energy to 100
        print("You use an Energy Cell. Your phaser is fully charged!")
    else:
        print("You don't have an Energy Cell and Phaser.")

def examine_phaser():
    """Checks if the player has a phaser and displays the current energy level."""
    if "Phaser" in inventory["backpack"] or "Phaser" in inventory["hands"]:
        print(f"You notice that your phaser has three settings: stun, medium, and kill. Your Phaser's current energy level is: {energy}")
    else:
        print("You do not have a Phaser to examine.")

def examine_vial():
    if "Vial" in inventory["backpack"]:
        print(f"The vial is filled with a mysterious red liquid.")
    else:
        print("You don't have a vial.")

def drink_vial():
    if "Vial" not in inventory["backpack"]:
        print("You do not have a vial.")
        return

    inventory["backpack"].remove("Vial")
    print_paragraph("You drink the vial and seconds later you feel the muscles in your stomach involunarily tighten. Your legs collapse beneath you, and you double up in extreme pain. The vial contained a deadly poison!")
    input()  # Wait for the player to press Enter
    display_image("dead.png")
    exit()

def drink_spirits():
    if "Spirits" not in inventory["backpack"]:
        print("You do not have spirits.")
        return

    inventory["backpack"].remove("Spirits")
    print("You imbibe the spirits!")
    

def read_book():
    if "Book" in inventory["backpack"]:
        print_paragraph("You scan through the book and notice several interesting pictures and diagrams. In the first chapter, you find a line graph showing the brain-body relationships of several different mammals, including dolphins, monkeys, and squirrels. You get to the appendix, and it begins listing the numerical brain body mass ratios of different species in alphabetical order. Cat-1:100, Dog-1:125, Elephant-1:560, Frog-1:172, Hippopotamus-1:2789... The back of the 'H' page ends with Horse-1:600. And the following page is torn out.")
    else:
        print("You do not have a book.")

def read_message():
    if "Message" in inventory["backpack"]:
        print("'The black egg is sensitive to time.'")
    else:
        print("You do not have a message.")

def look_clock():
    
    current_time = datetime.now()  # Get the real-world current time
    formatted_time = current_time.strftime("%I:%M %p").lstrip("0")  # Normal time format
    print(f"The time on the clock is {formatted_time}.")
    

def look_watch():
    """Check and display the watch time, handling time reversal if necessary."""
    global time_reversed, reversal_start_time, reversal_distortion
    if reversal_distortion != 0:
        current_time = datetime.now() - reversal_distortion  # Get the real-world current time         
    else:
        current_time = datetime.now()
    formatted_time = current_time.strftime("%I:%M %p").lstrip("0")  # Normal time format

    if "Watch" in inventory["tunic"]:  # Player must have the watch
        if time_reversed and reversal_start_time:
            # Calculate time elapsed since entering the room
            time_difference = current_time - reversal_start_time  # timedelta object

            # Subtract this difference from the original time
            reversed_time = reversal_start_time - time_difference

            # Format the reversed time
            formatted_time = reversed_time.strftime("%I:%M %p").lstrip("0")
            print(f"The time on your watch appears to be {formatted_time}.")
        else:
            print(f"The time on your watch is {formatted_time}.")
    else:
        print("You do not have a watch.")

def check_time_reversal(current_room):
    """Check if the room has time reversal enabled."""
    global time_reversed, reversal_start_time, reversal_distortion, stored_reversal_start_time
    global stored_combat_skill, stored_endurance

    room_data = rooms[str(current_room)]
    
    if "time_reversal" in room_data and room_data["time_reversal"]:
        if not time_reversed:  # Only store the time when first entering a reversal zone
            time_reversed = True
            if reversal_distortion != 0:
                reversal_start_time = datetime.now() - reversal_distortion
                stored_reversal_start_time = reversal_start_time.strftime("%I:%M %p").lstrip("0")
            else:
                reversal_start_time = datetime.now()  # Store the entry time
                stored_reversal_start_time = reversal_start_time.strftime("%I:%M %p").lstrip("0")
            print("Time seems to be flowing in reverse...")
            stored_combat_skill = stats["Combat Skill"]
            stored_endurance = stats["current_endurance"]
            
    else:
        if time_reversed:  # Only print when actually exiting a time-reversed area
            print("Time feels normal again.")
            current_time = datetime.now()
            time_difference = current_time - reversal_start_time
            reversed_time = reversal_start_time - time_difference
            reversal_distortion = (reversal_start_time - reversed_time) * 2 #time distortion is permanent
        time_reversed = False
        
        reversal_start_time = None

def open_readme(file_path="sareadme.txt"):
    """Open the README file in the default text editor."""
    try:
        if os.name == "nt":  # Windows
            os.startfile(file_path)
        elif os.name == "posix":  # macOS or Linux
            subprocess.run(["open" if os.uname().sysname == "Darwin" else "xdg-open", file_path])
        else:
            print("Unsupported operating system.")
    except Exception as e:
        print(f"Error opening the file: {e}")

import difflib

def process_ai_response(result, choices, retry_attempts=2):
    """
    Processes the AI's response:
    - Matches response if it ends with a valid choice.
    - Rejects responses starting with "okay" or "alright" and requests a new response.
    - Returns the AI-generated response if no match is found.
    """
    
    # Normalize response for checking problematic phrases
    result_lower = result.lower().strip()

    # Step 1: Check if AI response starts with "okay" or "alright"
    if result_lower.startswith(("okay", "alright")) and retry_attempts > 0:
        print("DEBUG: AI response started with 'okay' or 'alright', requesting a new response...")
        return request_new_response()  # Request a new AI response (function below)

    # Step 2: Check if AI response matches an available choice
    for choice in choices:
        if result_lower.endswith(choice.lower().strip()):
            return {"type": "choice", "value": choice}  # Return the matched choice

    # Step 3: If no choice matched, return AI-generated response
    return {"type": "generated", "value": result}

def request_new_response():
    """
    Requests a new AI response when the first one starts with "okay" or "alright".
    This function should resend the same player input to the AI and get a new response.
    """
    try:
        # Reuse the same prompt setup from your AI request function
        response = requests.post("YOUR_AI_API_ENDPOINT", headers={"Authorization": "Bearer YOUR_API_KEY"}, json={"your_payload": "data"})
        response.raise_for_status()
        new_result = response.json()["choices"][0]["message"]["content"].strip()
        return process_ai_response(new_result, choices, retry_attempts=retry_attempts - 1)  # Recursive call with reduced retries

    except Exception as e:
        return {"type": "error", "value": f"Error requesting new AI response: {str(e)}"}

def interpret_player_input(player_input, data, current_room):
    """
    Use DeepSeek-R1 to interpret player input.
    - player_input: The raw input from the player.
    - data: Context for the interpretation, including the room description and available choices.
    - current_room: The player's current room, used to modify AI behavior.
    """
    global conversation_history  # Use the global conversation history
    description = data["description"]
    hidden_text = data.get("hidden_text", "")
    dropped_items = data.get("dropped_items", "")
    choices = list(data["choices"].keys())  # Available choices in the room

    retry_attempts = 3  # Set the maximum number of retries

    if player_input.lower().strip() == "north" or player_input.lower().strip() == "n":
        player_input = "go north"
    if player_input.lower().strip() == "south" or player_input.lower().strip() == "s":
        player_input = "go south"
    if player_input.lower().strip() == "east" or player_input.lower().strip() == "e":
        player_input = "go east"
    if player_input.lower().strip() == "west" or player_input.lower().strip() == "w":
        player_input = "go west"
    if player_input.lower().strip() == "northwest" or player_input.lower().strip() == "nw":
        player_input = "go northwest"
    if player_input.lower().strip() == "northeast" or player_input.lower().strip() == "ne":
        player_input = "go northeast"
    if player_input.lower().strip() == "southeast" or player_input.lower().strip() == "se":
        player_input = "go southeast"
    if player_input.lower().strip() == "southwest" or player_input.lower().strip() == "sw":
        player_input = "go southwest"
    if player_input.lower().strip() == "bow" or player_input.lower().strip() == "b":
        player_input = "go bow"
    if player_input.lower().strip() == "port" or player_input.lower().strip() == "p":
        player_input = "go port"
    if player_input.lower().strip() == "starboard":
        player_input = "go starboard"
    if player_input.lower().strip() == "aft" or player_input.lower().strip() == "a":
        player_input = "go aft"
    if player_input.lower().strip() == "port bow" or player_input.lower().strip() == "pb":
        player_input = "go port bow"
    if player_input.lower().strip() == "starboard bow" or player_input.lower().strip() == "sb":
        player_input = "go starboard bow"
    if player_input.lower().strip() == "port aft" or player_input.lower().strip() == "pa":
        player_input = "go port aft"
    if player_input.lower().strip() == "starboard aft" or player_input.lower().strip() == "sa":
        player_input = "go starboard aft"
    if player_input.lower().strip() == "up" or player_input.lower().strip() == "u":
        player_input = "go up"
    if player_input.lower().strip() == "down" or player_input.lower().strip() == "d":
        player_input = "go down"
    
    
        # AI disabled: simple matching logic with case insensitivity
    for choice in choices:
        if player_input.lower().strip() == choice.lower().strip():
            return {"type": "choice", "value": choice}
    

    conversation_history.append({"role": "user", "content": f"Player input: {player_input}"})

    while retry_attempts > 0:
        try:
            # Change AI behavior depending on the room
            if current_room in [184, 560, 571, 188]:
                system_message = {
                    "role": "system",
                    "content": (
                        "You are an AI assisting with interpreting commands in a text adventure game. "
                        "The player is in conversation with a character. "
                        "Generate responses based on the room context and conversation history. "
                        "If the player asks a question, answer it naturally as the character would.\n\n"
                        "If the player leaves or goes in any direction or says goodbye to the character, return the response 'goodbye' in lowercase with no punctuation."
                        "Past conversation history:\n"
                        + "\n".join([f"{msg['role'].capitalize()}: {msg['content']}" for msg in conversation_history])
                    )
                }
            if current_room in [270]:
                system_message = {
                    "role": "system",
                    "content": (
                        "You are an AI assisting with interpreting commands in a text adventure game. "
                        "The player is in conversation with a character. "
                        "Generate responses based on the room context and conversation history. "
                        "If the player asks a question, answer it naturally as the character would.\n\n"
                        "If the player tries to run away or takes any hostile action, return the response 'goodbye' in lowercase with no punctuation."
                        "Past conversation history:\n"
                        + "\n".join([f"{msg['role'].capitalize()}: {msg['content']}" for msg in conversation_history])
                    )
                }
            if current_room in [27, 118, 94, 408]:
                system_message = {
                    "role": "system",
                    "content": (
                        "You are an AI assisting with interpreting commands in a text adventure game. "
                        "The player is in conversation with a character. "
                        "Generate responses based on the room context and conversation history. "
                        "If the player asks a question, answer it naturally as the character would.\n\n"
                        "Past conversation history:\n"
                        + "\n".join([f"{msg['role'].capitalize()}: {msg['content']}" for msg in conversation_history])
                    )
                }
            if current_room in [542]:
                system_message = {
                    "role": "system",
                    "content": (
                        "You are an AI assisting with interpreting commands in a text adventure game. "
                        "The player is doing a stand up comedy set. "
                        "Generate descriptions of audience feedback based on how funny his joke is.\n\n"
                        "Past conversation history:\n"
                        + "\n".join([f"{msg['role'].capitalize()}: {msg['content']}" for msg in conversation_history])
                    )
                }
            if current_room in [23, 343, 15]:
                system_message = {
                    "role": "system",
                    "content": (
                        "You are an AI assisting with interpreting commands in a text adventure game. Do not show your thought process."
                        "The player may input commands that need to match the available choices or global actions. "
                        "If you interpret the player input as matching one of the available choices in the room, "
                        "please return a response consisting of ONLY that choice as an exact match in lowercase, with no punctuation. "
                        "Any synonym for take or pick up or put on or equip or keep should be treated the same as take. "
                        "Any synonym for drop or put down or take off or unequip should be treated the same as drop. "
                        "If the player's input matches two or more choices, return only one. "
                        "If no choices are similar, generate a response based on the player's intent, with proper casing and punctuation. "
                        "If the player wants to look at or search the area, use the context to generate a response with proper casing and punctuation. "
                        "The only takeable items in any room are in the dropped items section. Do not invent other items. "
                        "Do not explicitly tell the player what his choices in the room are. "
                        "Never generate a response saying a player picked up or equipped an item. "
                        "If the player asks a question, use the context to answer it with proper casing and punctuation. "
                        + "\n".join([f"{msg['role'].capitalize()}: {msg['content']}" for msg in conversation_history])
                    )
                }    
            else:
                system_message = {
                    "role": "system",
                    "content": (
                        "You are an AI assisting with interpreting commands in a text adventure game. Do not show your thought process."
                        "The player may input commands that need to match the available choices or global actions. "
                        "If you interpret the player input as matching one of the available choices in the room, "
                        "please return a response consisting of ONLY that choice as an exact match in lowercase, with no punctuation. "
                        "Any synonym for take or pick up or put on or equip or keep should be treated the same as take. "
                        "Any synonym for drop or put down or take off or unequip should be treated the same as drop. "
                        "If the player's input matches two or more choices, return only one. "
                        "If no choices are similar, generate a response based on the player's intent, with proper casing and punctuation. "
                        "If the player wants to look at or search the area, use the context to generate a response with proper casing and punctuation. "
                        "A non matching look or search action should always include a list of the dropped items. "
                        "The only takeable items in any room are in the dropped items section. Do not invent other items. "
                        "Do not explicitly tell the player what his choices in the room are. "
                        "Never generate a response saying a player picked up or equipped an item. "
                        "If the player asks a question, use the context to answer it with proper casing and punctuation. "
                    )
                }

            formatted_inventory = ', '.join([
                f"{category}: {', '.join(items)}" for category, items in inventory.items() if items
            ]) if inventory else "Inventory is empty."

            # Add the room context
            room_context = [
                {"role": "user", "content": f"Room description: {description}"},
                {"role": "user", "content": f"Available choices: {', '.join(choices)}"},
                {"role": "user", "content": f"Hidden details: {hidden_text}"},
                {"role": "user", "content": f"Items in the room: {dropped_items}"},
                {"role": "user", "content": f"Player inventory: {formatted_inventory}"},
                {"role": "user", "content": f"Player input: {player_input}"}
            ]

            # DeepSeek API request
            headers = {
                "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
                "Content-Type": "application/json"
            }

            payload = {
                "model": "openrouter/sonoma-sky-alpha",
                "messages": [system_message] + room_context,
                "stream": False,
                "temperature": 0.6,
                "max_tokens": 2000
            }

            response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=payload)
            response.raise_for_status()  # Raise error for bad responses
            result = response.json()["choices"][0]["message"]["content"].strip()

            # Debugging: Print raw AI output
            for choice in choices:
                if result.lower().strip().endswith(choice.lower().strip()):
                    return {"type": "choice", "value": choice}

        # **Step 2: If the response starts with "okay" or "alright", retry**
            if result.lower().startswith(("okay", "alright")):
                retry_attempts -= 1
                

                if retry_attempts == 0:
                    print("Please rephrase your input.")  # Final fallback response
                    return {"type": "generated", "value": ""}
                continue  # Retry

        # **Step 3: If no valid choice found, treat it as a generated response**
            return {"type": "generated", "value": result}

        except Exception as e:
            return {"type": "error", "value": f"Error during AI interpretation: {str(e)}"}

# If retries run out, return the last generated response
    return {"type": "generated", "value": result}

def increase_hunger():
    """Increase the hunger counter and reduce endurance."""
    stats["hunger_counter"] += 1
    print(f"You feel hungrier. Hunger counter is now {stats['hunger_counter']}.")

    # Reduce maximum endurance and adjust current endurance accordingly
    stats["max_endurance"] -= 3
    stats["current_endurance"] -= 3

    print(f"Your maximum health is now {stats['max_endurance']}.")
    print(f"Your current health is now {stats['current_endurance']}.")

    if stats["current_endurance"] <= 0:
        print("You have been defeated!")
        input()  # Wait for the player to press Enter
        display_image("dead.png")
        exit()
        
def restore_health(current_room):
    room_data = rooms[str(current_room)].get("restore_health_event", {})
    restore_amount = room_data.get("restore_amount", 0)
    if stats["current_endurance"] < stats["max_endurance"]:
        stats["current_endurance"] += restore_amount
        print(f"You feel refreshed and regain {restore_amount} health!")
        print(f"Current Endurance: {stats['current_endurance']}/{stats['max_endurance']}")

def restore_endurance_if_not_hungry(current_room):
    """Restores 1 endurance point if the player's hunger counter is 0."""
    room_data = rooms[str(current_room)].get("endurance_restore_event", {})
    restore_amount = room_data.get("restore_amount", 0)

    if stats["hunger_counter"] == 0 and stats["current_endurance"] < stats["max_endurance"]:
        stats["current_endurance"] += restore_amount
        print(f"You feel refreshed and regain {restore_amount} health!")
        print(f"Current Endurance: {stats['current_endurance']}/{stats['max_endurance']}")
    elif stats["hunger_counter"] > 0:
        print("You are too hungry to recover any health!")

def place_wager(current_room):
    """Allows the player to place a wager for a dice game."""
    global wager_amount  # Store for later use

    room_data = rooms[str(current_room)]  # Get room data
    wager_event = room_data.get("wager_event", {})

    min_wager = wager_event.get("min_bet", 3)
    failure_room = wager_event.get("failure_room", current_room)  # Default: stay in room
    success_room = wager_event.get("success_room", current_room)  # Default: stay in room

    print("You must wager at least 3 dollars to play.")
    print(f"You currently have {inventory['wallet']['Dollars']} dollars.")

    try:
        wager_amount = int(input("Enter your wager amount: ").strip())

        if wager_amount < min_wager or wager_amount > inventory["wallet"]["Dollars"]:
            print(f"Invalid wager! You must bet at least {min_wager} dollars and cannot bet more than you have.")
            return failure_room  # Move to the room specified in JSON for failure

        # Deduct the wager from the player's wallet
        inventory["wallet"]["Dollars"] -= wager_amount
        print(f"You wager {wager_amount} dollars. You now have {inventory['wallet']['Dollars']} dollars left.")

        return success_room  # Move to the room specified in JSON for success

    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return failure_room

def hunt_for_food():
    """Allows the player to hunt for food if they have the Hunting skill."""
    if "Hunting" not in stats["Selected Skills"]:
        print("You do not have the Hunting skill. You cannot hunt for food.")
        return
    
    if len(inventory["backpack"]) >= BACKPACK_LIMIT:
        print("Your backpack is full! You cannot carry more meals.")
        return
    
    inventory["backpack"].append("Meal")
    print("You successfully hunted for food and added a Meal to your backpack.")

def roll_dice_game(current_room):
    """Simulates a dice game where the player competes against two computer opponents."""
    global wager_amount

    room_data = rooms[str(current_room)].get("roll_dice", {})
    next_room = room_data.get("next_room", current_room)  # Default: Stay in the same room

    if wager_amount is None:
        print("Error: No wager has been placed.")
        return next_room  # Move to the next room regardless

    # Roll 2d6 for each participant
    player_dice = (random.randint(1, 6), random.randint(1, 6))
    computer_1_dice = (random.randint(1, 6), random.randint(1, 6))
    computer_2_dice = (random.randint(1, 6), random.randint(1, 6))

    player_total = sum(player_dice)
    computer_1_total = sum(computer_1_dice)
    computer_2_total = sum(computer_2_dice)

    print("\nThe dice are rolled!")
    print(f"You rolled: {player_dice} → Total: {player_total}")
    print(f"Computer 1 rolled: {computer_1_dice} → Total: {computer_1_total}")
    print(f"Computer 2 rolled: {computer_2_dice} → Total: {computer_2_total}")

    # Check for snake eyes (1 + 1)
    player_snake_eyes = player_dice == (1, 1)
    computer_1_snake_eyes = computer_1_dice == (1, 1)
    computer_2_snake_eyes = computer_2_dice == (1, 1)

    # Determine winnings
    if player_snake_eyes and not (computer_1_snake_eyes or computer_2_snake_eyes):
        winnings = wager_amount * 3
        print("You rolled snake eyes! You win 3x your wager!")
    elif player_snake_eyes and (computer_1_snake_eyes or computer_2_snake_eyes) and not (computer_1_snake_eyes and computer_2_snake_eyes):
        winnings = int(wager_amount * 1.5)
        print("You and another player rolled snake eyes! You win 1.5x your wager!")
    elif player_snake_eyes and computer_1_snake_eyes and computer_2_snake_eyes:
        winnings = wager_amount
        print("All three players rolled snake eyes! You win back your wager!")
    else:
        highest_score = max(player_total, computer_1_total, computer_2_total)
        highest_players = sum(1 for total in [player_total, computer_1_total, computer_2_total] if total == highest_score)

        if player_total == highest_score and highest_players == 1:
            winnings = wager_amount * 3
            print("You rolled the highest total! You win 3x your wager!")
        elif player_total == highest_score and highest_players == 2:
            winnings = int(wager_amount * 1.5)
            print("You tied for the highest total! You win 1.5x your wager!")
        elif player_total == highest_score and highest_players == 3:
            winnings = wager_amount
            print("All three players tied! You win back your wager!")
        else:
            winnings = 0
            print("You lost the game. Better luck next time!")

    # Add winnings to player's wallet
    if winnings > 0:
        inventory["wallet"]["Dollars"] += winnings
        print(f"You receive {winnings} dollars. New balance: {inventory['wallet']['Dollars']} dollars.")
    else:
        print(f"You lost your wager of {wager_amount} dollars.")

    # Reset wager
    wager_amount = None

    return next_room

def sell_item(current_room):
    """Sell an item in the current room if the room has a selling event."""
    
    room_data = rooms.get(str(current_room), {})
    
    if "sell_item_event" in room_data:
        sell_event = room_data["sell_item_event"]
        item_to_sell = sell_event.get("item")
        sell_price = sell_event.get("price", 0)

        # Check where the item might be in the inventory
        item_found = None
        category_found = None

        for category, items in inventory.items():
            if item_to_sell in items:
                item_found = item_to_sell
                category_found = category
                break  # Stop searching once the item is found

        if item_found and category_found:
            # Remove the item from the inventory
            inventory[category_found].remove(item_found)
            
            # Ensure the wallet exists and update it
            if "Dollars" not in inventory["wallet"]:
                inventory["wallet"]["Dollars"] = 0  # Initialize if missing

            inventory["wallet"]["Dollars"] += sell_price

            print(f"You sold {item_to_sell} for {sell_price} dollars.")
            print(f"New Balance: {inventory['wallet']['Dollars']} dollars.")
        else:
            print(f"You do not have {item_to_sell} to sell.")
    else:
        print("There is nothing to sell here.")

def evaluate_charisma(conversation_history):
    """
    Use AI to evaluate the player's charisma based on the conversation history.
    Returns a disposition value: 2 if the player is judged to be charismatic, 1 otherwise.
    """
    try:
        # Create the system message to guide the AI's evaluation
        system_message = {
            "role": "system",
            "content": (
                "You are an AI evaluating the player's charisma in a text adventure game."
                "Analyze the conversation history and interactions. Judge whether the player "
                "is charismatic or not based on their responses and actions."
                "Respond with 'charismatic' if the player is judged charismatic, or 'not charismatic' otherwise. "
                "Do not include any other words or explanations."
            )
        }

        # Include the conversation history
        messages = [system_message] + conversation_history

        # Query the AI model for evaluation
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=messages
        )

        # Extract the AI's judgment
        result = response["choices"][0]["message"]["content"].strip().lower()

        # Assign disposition value based on the AI's judgment
        if result == "charismatic":
            disposition = 2
        elif result == "not charismatic":
            disposition = 1
        else:
            raise ValueError("Unexpected response from AI: " + result)

        # Debug: Log the result
        print(f"Charisma Check: {result}")
        return disposition

    except Exception as e:
        print(f"Error evaluating charisma: {e}")
        return 1

def evaluate_funniness(conversation_history):
    """
    Use AI to evaluate the player's charisma based on the conversation history.
    Returns a disposition value: 2 if the player is judged to be charismatic, 1 otherwise.
    """
    try:
        # Create the system message to guide the AI's evaluation
        system_message = {
            "role": "system",
            "content": (
                "You are an AI evaluating the player's funniness in a text adventure game."
                "Analyze the conversation history. Judge how funny the player's jokes were."
                "Rate the entire stand up set from 1 to 10, 1 being unfunny, 10 being the funniest. "
                "Respond only with the number 1, 2, 3, 4, 5, 6, 7, 8, 9, or 10. "
                "Do not include any other words or explanations."
            )
        }

        # Include the conversation history
        messages = [system_message] + conversation_history

        # Query the AI model for evaluation
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=messages
        )

        # Extract the AI's judgment
        result = response["choices"][0]["message"]["content"].strip().lower()

        # Assign disposition value based on the AI's judgment
        if result == "1":
            disposition = 0
        elif result == "2":
            disposition = 63
        elif result == "3":
            disposition = 125
        elif result == "4":
            disposition = 188
        elif result == "5":
            disposition = 251
        elif result == "6":
            disposition = 314
        elif result == "7":
            disposition = 377
        elif result == "8":
            disposition = 407
        elif result == "9":
            disposition = 457
        elif result == "10":
            disposition = 500
        else:
            raise ValueError("Unexpected response from AI: " + result)

        # Debug: Log the result
        print(f"Charisma Check: {result}")
        return disposition

    except Exception as e:
        print(f"Error evaluating charisma: {e}")
        return 0

def evaluate_convincingness(conversation_history):
    """
    Use AI to evaluate the player's charisma based on the conversation history.
    Returns a disposition value: 2 if the player is judged to be charismatic, 1 otherwise.
    """
    try:
        # Create the system message to guide the AI's evaluation
        system_message = {
            "role": "system",
            "content": (
                "You are an AI evaluating the player's convincingness in a text adventure game."
                "Analyze the conversation history and interactions. The player is trying "
                "to pretend he is a guard and convince the mechanic to leave his post."
                "Judge whether the player was successful based on the responses of the player and mechanic."
                "Respond with 'convincing' if the player is judged convincing, or 'not convincing' otherwise. "
                "Do not include any other words or explanations."
            )
        }

        # Include the conversation history
        messages = [system_message] + conversation_history

        # Query the AI model for evaluation
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=messages
        )

        # Extract the AI's judgment
        result = response["choices"][0]["message"]["content"].strip().lower()

        # Assign disposition value based on the AI's judgment
        if result == "convincing":
            disposition = 2
        elif result == "not convincing":
            disposition = 1
        else:
            raise ValueError("Unexpected response from AI: " + result)

        # Debug: Log the result
        print(f"Charisma Check: {result}")
        return disposition

    except Exception as e:
        print(f"Error evaluating charisma: {e}")
        return 1

def evaluate_friendliness(conversation_history):
    """
    Use AI to evaluate the player's charisma based on the conversation history.
    Returns a disposition value: 2 if the player is judged to be charismatic, 1 otherwise.
    """
    try:
        # Create the system message to guide the AI's evaluation
        system_message = {
            "role": "system",
            "content": (
                "You are an AI evaluating the player's friendliness in a text adventure game."
                "Analyze the conversation history and interactions. Judge whether the player "
                "is generally being nice and sociable or not based on their responses and actions."
                "Respond with 'friendly' if the player is judged friendly, or 'not friendly' otherwise. "
                "Do not include any other words or explanations."
            )
        }

        # Include the conversation history
        messages = [system_message] + conversation_history

        # Query the AI model for evaluation
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=messages
        )

        # Extract the AI's judgment
        result = response["choices"][0]["message"]["content"].strip().lower()

        # Assign disposition value based on the AI's judgment
        if result == "friendly":
            disposition = 2
        elif result == "not friendly":
            disposition = 1
        else:
            raise ValueError("Unexpected response from AI: " + result)

        # Debug: Log the result
        print(f"Charisma Check: {result}")
        return disposition

    except Exception as e:
        print(f"Error evaluating charisma: {e}")
        return 1

def consume_meal():
    """Consume a meal to reset hunger and restore endurance."""
    if "Meal" not in inventory["backpack"]:
        print("You do not have any meals to eat.")
        return

    inventory["backpack"].remove("Meal")
    print("You eat a meal and feel reinvigorated.")

    if stats["hunger_counter"] > 0:
        # Reset hunger counter
        stats["hunger_counter"] -= 1

        # Restore maximum endurance and adjust current endurance accordingly
        stats["max_endurance"] += 3
        stats["current_endurance"] += 3 

        print(f"Your hunger is reduced. Maximum health restored to {stats['max_endurance']}.")
        print(f"Your current health is now {stats['current_endurance']}.")
    else:
        print("You feel full.")

def eat_replicated_meal():
    if "Replicated Meal" not in inventory["backpack"]:
        print("You do not have a replicated meal to eat.")
        return

    print_paragraph("You eat the meal and seconds later you feel the muscles in your stomach involunarily tighten. Your legs collapse beneath you, and you double up in extreme pain. The meal contained a deadly poison!")
    input()  # Wait for the player to press Enter
    display_image("dead.png")
    exit()

def consume_fruit():
    """Consume a meal to reset hunger and restore endurance."""
    if "Green Fruit" not in inventory["backpack"]:
        print("You do not have any green fruit to eat.")
        return

    inventory["backpack"].remove("Green Fruit")
    print("You eat a meal and feel reinvigorated.")

    if stats["hunger_counter"] > 0:
        # Reset hunger counter
        stats["hunger_counter"] -= 1

        # Restore maximum endurance and adjust current endurance accordingly
        stats["max_endurance"] += 3
        stats["current_endurance"] += 3 

        print(f"Your hunger is reduced. Maximum health restored to {stats['max_endurance']}.")
        print(f"Your current health is now {stats['current_endurance']}.")
    else:
        print("You feel full.")

def consume_poison_fruit():
    if "Red Fruit" not in inventory["backpack"]:
        print("You do not have any red fruit to eat.")
        return

    inventory["backpack"].remove("Red Fruit")
    print_paragraph("The red fruit tastes very interesting, a bit like huckleberries. You eat three more bites and then stand up to get ready to continue when suddenly you feel the muscles in your stomach involunarily tighten. Your legs collapse beneath you, and you double up in extreme pain. The fruit contained a deadly poison!")
    input()  # Wait for the player to press Enter
    display_image("dead.png")
    exit()

def turn_off_lantern(current_room):
    global torch_active, torch_duration
    if torch_active:
        if "Lantern" in inventory["backpack"]:
            torch_active = False
            print("You turn off the lantern.")
            room_data = rooms[str(current_room)]
            if "torch_off_redirect" in room_data:
                new_room = room_data["torch_off_redirect"]
                return new_room
        else:
            print("You do not have a lantern.")

    else:
        print("The lantern is not on.")

    return current_room

def light_torch(current_room):
    """Allows the player to light a torch if they have a torch."""
    global torch_active, torch_duration

    if torch_active:
        print("The lantern is already on.")
        return current_room  # Ensure the function always returns a room number

    if "Lantern" in inventory["backpack"]:
        torch_active = True
      # Torch lasts for 5 rooms
        print("You light the lantern. It illuminates your surroundings.")

        room_data = rooms[str(current_room)]
        if "torch_lit_redirect" in room_data:
            new_room = room_data["torch_lit_redirect"]
            
            return new_room  # Ensure it actually returns the new room

    else:
        print("You do not have a lantern in your inventory.")

    return current_room

def consume_alether_potion():
    """Consume the Alether Potion to boost Combat Skill temporarily."""
    global alether_effect_counter
    
    if "Stimpack" in inventory["backpack"]:
        inventory["backpack"].remove("Stimpack")
        alether_effect_counter = 5  # Set the effect counter
        stats["Combat Skill"] += 2  # Apply the combat skill boost
        print("You inject the stimpack. Your Combat Skill increases by 2!")
        print(f"Combat Skill: {stats['Combat Skill']}")
    else:
        print("You do not have a stimpack.")

def update_alether_effect():
    """Update the Alether Potion effect duration."""
    global alether_effect_counter
    
    if alether_effect_counter > 0:
        alether_effect_counter -= 1
        if alether_effect_counter == 0:
            stats["Combat Skill"] -= 2  # Remove the combat skill boost
            print("The effects of the stimpack wear off.")

def lose_item(item_type):
    """Removes an item of the specified type from the player's inventory."""
    if item_type == "hands":
        # Check if the player has weapons in their hands
        if len(inventory["hands"]) == 0:
            print("You have no weapons to lose.")
            return
        elif len(inventory["hands"]) == 1:
            # Lose the only weapon
            lost_weapon = inventory["hands"].pop(0)
            stats["Combat Skill"] -= 4
            print("You lose 4 combat skill for being unarmed.")
            if stats.get("Melee") and lost_weapon == stats.get("Melee", "").lower():
                stats["Combat Skill"] -= 2
                print("You lose 2 combat skill for losing the weapon you are specialized in.")
            print(f"You lost your only weapon: {lost_weapon}.")
        else:
            # Lose one randomly selected weapon
            lost_weapon = random.choice(inventory["hands"])
            inventory["hands"].remove(lost_weapon)
            if stats.get("Melee") and lost_weapon.lower() == stats.get("Melee", "").lower():
                # Only reduce Combat Skill if no other matching weapon remains equipped
                if not any(weapon.lower() == lost_weapon.lower() for weapon in inventory["hands"]):
                    stats["Combat Skill"] -= 2
                    print("You lost 2 Combat Skill for discarding your weapon with Melee.")
                else:
                    print("You still have another weapon with Melee equipped, no Combat Skill penalty.")
    else:
        print(f"No logic defined to lose items of type '{item_type}'.")

def lose_all_items():
    """Removes all items from the player's inventory and adjusts stats."""
    # Clear weapons (hands)
    lost_weapons = inventory["hands"][:]
    inventory["hands"] = []
    if lost_weapons:
        stats["Combat Skill"] -= 4  # Adjust Combat Skill for being unarmed
        print("You lost all your weapons! Combat Skill reduced by 4.")
        if "Laser Sword" in lost_weapons:
            stats["Combat Skill"] -= 8
            print("You lost your laser sword! Combat Skill reduced by 8.")
        # Check if any of the lost weapons matches Weaponskill
        if stats.get("Melee") and stats.get("Melee", "").lower() in (w.lower() for w in lost_weapons):
            stats["Combat Skill"] -= 2
            print("You lost your weapon with Weaponskill! Combat Skill reduced by an additional 2.")
    
    # Handle backpack items
    lost_backpack_items = inventory["backpack"][:]
    inventory["backpack"] = []
    if lost_backpack_items:
        print(f"Your backpack was emptied of: {', '.join(lost_backpack_items)}.")

    # Additional feedback for clarity
    if not lost_weapons and not lost_backpack_items:
        print("You have nothing left to lose!")

def track_all_items():
    global prison_lost_weapons
    global prison_lost_backpack_items
    global prison_lost_head_items
    global prison_lost_chest_items
    global tracked_wallet

    prison_lost_weapons = inventory["hands"][:]
    prison_lost_backpack_items = inventory["backpack"][:]
    prison_lost_head_items = inventory["head"][:]
    prison_lost_chest_items = inventory["chest"][:]
    if inventory["wallet"]["Dollars"] > 0:
        tracked_wallet = inventory["wallet"]["Dollars"]

    rooms["626"]["dropped_items"].extend(
        prison_lost_weapons +
        prison_lost_backpack_items +
        prison_lost_head_items +
        prison_lost_chest_items +
        [(str(tracked_wallet) + " Dollars")]
    )

    

def lose_track_all_items():
    global prison_lost_weapons
    global prison_lost_backpack_items
    global prison_lost_tunic_items
    global prison_lost_head_items
    global prison_lost_chest_items
    """Removes all items from the player's inventory and adjusts stats."""
    # Clear weapons (hands)
    prison_lost_weapons = inventory["hands"][:]
    inventory["hands"] = []
    if prison_lost_weapons:
        stats["Combat Skill"] -= 4  # Adjust Combat Skill for being unarmed
        print("You lost all your weapons! Combat Skill reduced by 4.")
        if "Laser Sword" in prison_lost_weapons:
            stats["Combat Skill"] -= 8
            print("You lost your laser sword! Combat Skill reduced by 8.")

        # Check if any of the lost weapons matches Weaponskill
        if stats.get("Melee") and stats.get("Melee", "").lower() in (w.lower() for w in prison_lost_weapons):
            stats["Combat Skill"] -= 2
            print("You lost your weapon with Weaponskill! Combat Skill reduced by an additional 2.")
    
    # Handle backpack items
    prison_lost_backpack_items = inventory["backpack"][:]
    inventory["backpack"] = []
    if prison_lost_backpack_items:
        print(f"Your backpack was emptied of: {', '.join(prison_lost_backpack_items)}.")

    prison_lost_head_items = inventory["head"][:]
    inventory["head"] = []
    if prison_lost_head_items:
        print(f"Your helmet was taken.")

    prison_lost_chest_items = inventory["chest"][:]
    inventory["chest"] = []
    if prison_lost_chest_items:
        print(f"Your spacesuit was taken.")

    rooms["448"]["dropped_items"].extend(
        prison_lost_weapons +
        prison_lost_backpack_items +
        prison_lost_head_items +
        prison_lost_chest_items
    )
    
def lose_backpack():
    lost_backpack_items = inventory["backpack"][:]
    inventory["backpack"] = []
    if lost_backpack_items:
        print(f"Your backpack was emptied of: {', '.join(lost_backpack_items)}.")

def lose_weapons():
    """Removes all weapons from the player's inventory and adjusts stats."""
    lost_weapons = inventory["hands"][:]
    inventory["hands"] = []
    
    if lost_weapons:
        # Apply the general penalty for being unarmed
        stats["Combat Skill"] -= 4
        print("You lost all your weapons! Combat Skill reduced by 4.")
        
        # Check if at least one of the lost weapons matches Weaponskill
        if stats.get("Melee"):
            weaponskill_weapon = stats.get("Melee", "").lower()
            if weaponskill_weapon in (w.lower() for w in lost_weapons):
                stats["Combat Skill"] -= 2  # Apply the penalty only once
                print("You lost your weapon with Weaponskill! Combat Skill reduced by an additional 2.")
            if "laser sword" in (w.lower() for w in lost_weapons):
                stats["Combat Skill"] -= 8
                print("You lost your laser sword. Combat Skill reduced by 8.")
    else:
        print("You have no weapons to lose.")

def handle_hunger_event():
    print("After a long journey, you feel extremely hungry.")
    increase_hunger()

def handle_player_input(player_input):
    if player_input.strip().lower() == "eat meal":
        consume_meal()
        return True  # Command handled
    return False    

def calculate_combat_skill():
    """Calculate Combat Skill with dynamic bonuses."""
    combat_skill = stats["Combat Skill"]  # Base Combat Skill
    for weapon in inventory["hands"]:
        if stats.get("Melee") and weapon.lower() == stats["Melee"].lower():
            combat_skill += 2  # Add bonus for matching Weaponskill
            print(f"Combat Skill increased by 2! (Matching Weaponskill: {weapon})")
    stats["Combat Skill"] = combat_skill

def check_combat_damage_redirect(current_room):
    global total_damage_taken

    room_data = rooms.get(str(current_room), {})
    damage_check = room_data.get("combat_damage_check")

    if damage_check:
        success_room = damage_check.get("success")  # If damage was taken

        if total_damage_taken > 0:
            print("You’re still feeling the pain from your last battle...")
            return success_room

    return current_room

def combat(player_stats, enemy_name, enemy_combat_skill, enemy_endurance, current_room, retreat_section=None, temp_combat_skill_mod=0, enemy_has_mind_shield=False, enemy_has_mind_blast=False, player_has_surprise_attack=False, poisonous=False, disengage_after=None, player_surprised=False):
    """Handles combat mechanics."""
    global torch_active, torch_duration
    global energy
    global phaser_setting
    global round_count
    global total_damage_taken
    global stored_combat_skill
    global stored_endurance

    print(f"\nYou are fighting {enemy_name}!")

    # Temporarily adjust the player's combat skill
    original_combat_skill = player_stats["Combat Skill"]
    surprise_attack_bonus_applied = False
    adjusted_combat_skill = player_stats["Combat Skill"] + temp_combat_skill_mod

    if "Mind Blast" in player_stats["Selected Skills"] and enemy_has_mind_shield == False:
        adjusted_combat_skill += 2
        print(f"Mind Blast activated! Combat Skill temporarily increased by 2.")
    elif "Mind Blast" in player_stats["Selected Skills"] and enemy_has_mind_shield == True:
        print(f"Mind Blast is ineffective against {enemy_name}'s Mind Shield.")

    if enemy_has_mind_blast and "Mind Shield" not in player_stats["Selected Skills"]:
        player_stats["Combat Skill"] -= 2
        print(f"The enemy uses Mind Blast! Combat Skill reduced by 2 (total: {player_stats['Combat Skill']}).")

    # Calculate combat ratio using the adjusted combat skill
    if current_room == 623:
        combat_ratio = adjusted_combat_skill - stored_combat_skill
    else:
        combat_ratio = adjusted_combat_skill - enemy_combat_skill

    # Roll for initiative
    player_initiative_roll = random.randint(1, 20) + combat_ratio
    enemy_initiative_roll = random.randint(1, 20)
    player_has_initiative = player_initiative_roll > enemy_initiative_roll

    print(f"Player Initiative Roll: {player_initiative_roll}")
    print(f"Enemy Initiative Roll: {enemy_initiative_roll}")
    print("You have the initiative!" if player_has_initiative else f"{enemy_name} has the initiative!")

    # Combat loop
    round_count = 0
    total_damage_taken = 0
    
    while player_stats["current_endurance"] > 0 and enemy_endurance > 0:
        round_count += 1
        player_damage_nullified = player_surprised and round_count == 1

        if disengage_after and round_count >= disengage_after["rounds"]:
            print(f"The {enemy_name} disengages from combat and retreats!")
            return disengage_after["room"]

        if player_has_surprise_attack and not surprise_attack_bonus_applied:
            combat_ratio += 2  # Apply the bonus to the combat ratio
            print(f"Surprise attack! Combat Skill temporarily increased by 2 for this round.")
            surprise_attack_bonus_applied = True
        
        print("\nWhat do you want to do?")
        print("1. Attack")
        print("2. Shoot")
        print("3. Use Stimpack")
        print("4. Evade")

        choice = input("Your choice: ").strip()
        choice = choice.lower()

        if choice == "set phaser to stun":
            damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
            print(f"{enemy_name} dealt {damage_player} damage to you.")
            player_stats["current_endurance"] -= damage_player
            total_damage_taken += damage_player
            set_phaser_stun()
            if poisonous and damage_player > 0:
                if current_room == 517 or current_room == 525:
                    print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                else:
                    print(f"The {enemy_name}'s attack was poisonous!")
                    print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
            
            if player_stats["current_endurance"] <= 0:
                print("You have been defeated!")
                input()  # Wait for the player to press Enter
                display_image("dead.png")
                exit()

        elif choice == "use energy cell":
            damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
            print(f"{enemy_name} dealt {damage_player} damage to you.")
            player_stats["current_endurance"] -= damage_player
            total_damage_taken += damage_player
            use_energy_cell()
            if poisonous and damage_player > 0:
                if current_room == 517 or current_room == 525:
                    print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                else:
                    print(f"The {enemy_name}'s attack was poisonous!")
                    print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
            
            if player_stats["current_endurance"] <= 0:
                print("You have been defeated!")
                input()  # Wait for the player to press Enter
                display_image("dead.png")
                exit()
                
        elif choice == "set phaser to medium":
            damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
            print(f"{enemy_name} dealt {damage_player} damage to you.")
            player_stats["current_endurance"] -= damage_player
            total_damage_taken += damage_player
            set_phaser_medium()
            if poisonous and damage_player > 0:
                if current_room == 517 or current_room == 525:
                    print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                else:
                    print(f"The {enemy_name}'s attack was poisonous!")
                    print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
            
            if player_stats["current_endurance"] <= 0:
                print("You have been defeated!")
                input()  # Wait for the player to press Enter
                display_image("dead.png")
                exit()

        elif choice == "set phaser to kill":
            damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
            print(f"{enemy_name} dealt {damage_player} damage to you.")
            player_stats["current_endurance"] -= damage_player
            total_damage_taken += damage_player
            set_phaser_kill()
            if poisonous and damage_player > 0:
                if current_room == 517 or current_room == 525:
                    print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                else:
                    print(f"The {enemy_name}'s attack was poisonous!")
                    print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
            
            if player_stats["current_endurance"] <= 0:
                print("You have been defeated!")
                input()  # Wait for the player to press Enter
                display_image("dead.png")
                exit()
            
        elif choice == "attack" or choice == "1":  # Attack
            damage_player, damage_enemy = resolve_combat_round(combat_ratio, player_has_initiative, player_stats, enemy_endurance)
            if player_damage_nullified:
                print("You're caught off guard and must parry the enemy's blow!")
                damage_enemy = 0
            print(f"You dealt {damage_enemy} damage to {enemy_name}.")
            print(f"{enemy_name} dealt {damage_player} damage to you.")
            if current_room == 623:
                stored_endurance -= damage_enemy
            else:
                enemy_endurance -= damage_enemy
            player_stats["current_endurance"] -= damage_player
            total_damage_taken += damage_player

            if poisonous and damage_player > 0:
                if current_room == 517 or current_room == 525:
                    print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                else:
                    print(f"The {enemy_name}'s attack was poisonous!")
                    print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
            
            if player_stats["current_endurance"] <= 0:
                print("You have been defeated!")
                input()  # Wait for the player to press Enter
                display_image("dead.png")
                exit()
            if enemy_endurance <= 0:
                print(f"You have defeated {enemy_name}!")
                break
            if current_room == 623 and stored_endurance <= 0:
                print("You have defeated yourself!")
                break
        elif choice == "evade" or choice == "4":  # Evade
            if retreat_section:
                print("You attempt to evade!")
                damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
                print(f"{enemy_name} dealt {damage_player} damage to you as you tried to flee.")
                player_stats["current_endurance"] -= damage_player
                total_damage_taken += damage_player
                if player_stats["current_endurance"] <= 0:
                    print("You have been defeated!")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                if poisonous and damage_player > 0:
                    if current_room == 517 or current_room == 525:
                        print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
                    else:
                        print(f"The {enemy_name}'s attack was poisonous!")
                        print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
                elif player_stats["current_endurance"] > 0:
                    print(f"Discretion is the better part of valor! You successfully retreated.")
                    return retreat_section
            else:
                print("You cannot escape this battle!")
        elif choice == "use medical kit":
            print("You cannot use that in battle.")

        elif choice == "use stimpack" or choice == "3":
            damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
            print(f"{enemy_name} dealt {damage_player} damage to you.")
            player_stats["current_endurance"] -= damage_player
            total_damage_taken += damage_player
            consume_alether_potion()  # Boost combat skill
            if player_stats["current_endurance"] <= 0:
                print("You have been defeated!")
                input()  # Wait for the player to press Enter
                display_image("dead.png")
                exit()
            if poisonous and damage_player > 0:
                if current_room == 517 or current_room == 525:
                    print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                else:
                    print(f"The {enemy_name}'s attack was poisonous!")
                    print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()   

        elif choice == "shoot" or choice == "2":  # Shoot with Phaser
            global energy  # Need to modify the global energy variable
    
            if "Phaser" in inventory["hands"]:  # Ensure the player has a Phaser equipped
                energy_cost = 0

        # Determine the energy cost based on the phaser setting
                if phaser_setting == 1:
                    energy_cost = 3
                elif phaser_setting == 2:
                    energy_cost = 6
                elif phaser_setting == 3:
                    energy_cost = 10

        # Check if the player has enough energy
                if energy >= energy_cost:
                    energy -= energy_cost  # Deduct the energy
                    damage_player, damage_enemy = resolve_combat_round(combat_ratio, player_has_initiative, player_stats, enemy_endurance)
                    damage_enemy *= phaser_setting  # Multiply enemy damage based on Phaser setting
                    if player_damage_nullified:
                        print("You are caught off guard and must parry the enemy's blow!")
                        damage_enemy = 0
                    print(f"You fired your Phaser on setting {phaser_setting}!")
                    print(f"You dealt {damage_enemy} damage to {enemy_name}.")
                    print(f"{enemy_name} dealt {damage_player} damage to you.")
                    if current_room == 623:
                        stored_endurance -= damage_enemy
                    else:
                        enemy_endurance -= damage_enemy
                    player_stats["current_endurance"] -= damage_player
                    total_damage_taken += damage_player
                else:
                    print("Your Phaser clicks but does not fire. You do not have enough energy!")
                    damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
                    print(f"{enemy_name} dealt {damage_player} damage to you.")
                    player_stats["current_endurance"] -= damage_player
                    total_damage_taken += damage_player
                

                if poisonous and damage_player > 0:
                    if current_room == 517 or current_room == 525:
                        print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
                    else:
                        print(f"The {enemy_name}'s attack was poisonous!")
                        print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()

                if player_stats["current_endurance"] <= 0:
                    print("You have been defeated!")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                if enemy_endurance <= 0:
                    print(f"You have defeated {enemy_name}!")
                    break
            else:
                print("You do not have a Phaser equipped! Choose another action.")
                
                

        elif choice == "turn on lantern":  # Player lights the torch
            if "Lantern" in inventory["backpack"]:
                print("You quickly light the lantern...")
                light_torch(current_room)
                
                # Remove temp_combat_skill_mod if it is -3
                if temp_combat_skill_mod == -3:
                    print("The lantern illuminates the area, removing the darkness penalty!")
                    temp_combat_skill_mod = 0
                    adjusted_combat_skill = player_stats["Combat Skill"] + temp_combat_skill_mod
                    print(f"Your Combat Skill is now restored to {adjusted_combat_skill}.")

                # Enemy gets a free attack
                damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
                print(f"While lighting the lantern, {enemy_name} strikes you for {damage_player} damage!")
                player_stats["current_endurance"] -= damage_player
                total_damage_taken += damage_player
                if player_stats["current_endurance"] <= 0:
                    print("You have been defeated!")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                elif poisonous and damage_player > 0:
                    if current_room == 517 or current_room == 525:
                        print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
                    else:
                        print(f"The {enemy_name}'s attack was poisonous!")
                        print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
            else:
                print("You don't have a lantern!")
        elif choice.startswith("drop") or choice.startswith("put down"):
            item_name = choice.split(" ", 1)[1]  # Extract the item name from input
            item_to_drop, key = drop_item(current_room, item_name)  # Get dropped item and its key
            if item_to_drop:
                
                damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
                print(f"While dropping the item, {enemy_name} strikes you for {damage_player} damage!")
                player_stats["current_endurance"] -= damage_player
                total_damage_taken += damage_player
                if player_stats["current_endurance"] <= 0:
                    print("You have been defeated!")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                elif poisonous and damage_player > 0:
                    if current_room == 517 or current_room == 525:
                        print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
                    else:
                        print(f"The {enemy_name}'s attack was poisonous!")
                        print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
        # Adjust combat skill if necessary
                if stats.get("Melee") and item_to_drop.lower() == stats.get("Melee", "").lower():
                    if not any(w.lower() == stats.get("Melee", "").lower() for w in inventory["hands"] if w != item_to_drop):
        # Apply the penalty only if this is the last weapon matching Weaponskill
                        adjusted_combat_skill -= 2
                        original_combat_skill -= 2
                        
                if key == "hands" and not inventory["hands"]:  # If hands are now empty
                    adjusted_combat_skill -= 4
                    original_combat_skill -= 4

                if item_to_drop.lower() == "laser sword" and item_to_drop.lower() not in [weapon.lower() for weapon in inventory["hands"]]:
                    adjusted_combat_skill -= 8
                    original_combat_skill -= 8
                    

                if item_to_drop.lower() == "phaser" and "phaser" not in [weapon.lower() for weapon in inventory["hands"]]:
                    if "Shooting" in stats["Selected Skills"]:
                        adjusted_combat_skill -= 2
                        original_combat_skill -= 2
                    
                    
            if current_room == 623:
                combat_ratio = adjusted_combat_skill - stored_combat_skill
            else:
                combat_ratio = adjusted_combat_skill - enemy_combat_skill
        elif choice.startswith("pick up") or choice.startswith("take"):
            item_name = choice.split(" ", 2)[2]  # Extract the item name from input
            item_to_pick, category = combat_pick_up(current_room, item_name)  # Get picked-up item and its category
            if item_to_pick:
                damage_player, _ = resolve_combat_round(combat_ratio, False, player_stats, enemy_endurance)
                print(f"While picking up the item, {enemy_name} strikes you for {damage_player} damage!")
                player_stats["current_endurance"] -= damage_player
                total_damage_taken += damage_player
                if player_stats["current_endurance"] <= 0:
                    print("You have been defeated!")
                    input()  # Wait for the player to press Enter
                    display_image("dead.png")
                    exit()
                if poisonous and damage_player > 0:
                    if current_room == 517 or current_room == 525:
                        print_paragraph(f"The enemy has punctured a hole in your space suit. This is enough to be fatal. Within seconds, you are killed by the atmospheric pressure of Mars.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
                    else:
                        print(f"The {enemy_name}'s attack was poisonous!")
                        print_paragraph("You feel your body weakening... The poison of the snake has entered your bloodstream and you can feel the muscles of your body involuntarily tightening and relaxing. Your legs suddenly collapse beneath you, and you feel the slimy coil of the snake tighten around your neck.")
                        input()  # Wait for the player to press Enter
                        display_image("dead.png")
                        exit()
        # Adjust combat skill if necessary
                if category == "hands" and len(inventory["hands"]) == 0:  # If hands were empty
                    adjusted_combat_skill += 4
                    original_combat_skill += 4
                    print("You are armed again! Combat Skill increased by 4.")
                if stats.get("Melee") and item_to_pick.lower() == stats.get("Melee", "").lower():
                    if not any(w.lower() == stats.get("Melee", "").lower() for w in inventory["hands"] if w != item_to_pick):
        # Apply the bonus only if this is the first time equipping this weapon
                        adjusted_combat_skill += 2
                        original_combat_skill += 2
                        
                    else:
                        print("You already have the Weaponskill bonus; no additional bonus applied.")
                if item_to_pick.lower() == "laser sword" and item_to_pick.lower() not in [weapon.lower() for weapon in inventory["hands"]]:
                    adjusted_combat_skill += 8
                    original_combat_skill += 8
                    print("The Laser Sword hums to life! Combat Skill increased by 8.")
                if item_to_pick.lower() == "phaser" and "phaser" not in [weapon.lower() for weapon in inventory["hands"]]:
                    if "Shooting" in stats["Selected Skills"]:
                        adjusted_combat_skill += 2
                        original_combat_skill += 2
                        print("You gained 2 combat skill for acquiring the weapon you are skilled in.")
                inventory[category].append(item_to_pick)
                
            else:
                print("You cannot take that item, or you need to be more specific.")
            if current_room == 623:
                combat_ratio = adjusted_combat_skill - stored_combat_skill
            else:
                combat_ratio = adjusted_combat_skill - enemy_combat_skill    
        elif choice == "character":
            print(f"\nCombat Skill: {stats['Combat Skill']}")
            print(f"Endurance: {stats['current_endurance']}/{stats['max_endurance']}")
            print(f"Selected Skills: {', '.join(stats['Selected Skills'])}")
        else:
            print("Invalid choice. Try again.")
            round_count -= 1
        if current_room == 623:
            combat_ratio = adjusted_combat_skill - stored_combat_skill
        else:
            combat_ratio = adjusted_combat_skill - enemy_combat_skill

    # Restore the player's original combat skill after the battle
    player_stats["Combat Skill"] = original_combat_skill

def drop_item(current_room, player_input):
    global torch_duration
    item_to_drop = None
    normalized_input = player_input.strip().lower()

    # Look for a matching item in inventory
    for key, items in inventory.items():
        if key == "wallet":
            continue
        for item in items:
            if item.lower() in normalized_input:
                item_to_drop = item
                break
        if item_to_drop:
            break

    # 🔥 AI fallback should go HERE — after the inventory loop
    if not item_to_drop and use_ai:
        try:
            system_prompt = {
                "role": "system",
                "content": (
                    "You are an assistant in a text adventure game. The player is trying to drop an item. "
                    "Based on the player's inventory and the player's input, "
                    "determine which item they most likely meant to drop. "
                    "Respond ONLY with the exact item name from the list. "
                    "If no clear match exists, respond with 'none'."
                )
            }

            formatted_inventory = ', '.join([
                f"{category}: {', '.join(items)}" for category, items in inventory.items() if items
            ]) if inventory else "Inventory is empty."

            user_prompt = {
                "role": "user",
                "content": (
                    f"Player inventory: {formatted_inventory}\n"
                    f"Player input: {player_input}"
                )
            }

            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[system_prompt, user_prompt],
                temperature=0.4,
                max_tokens=20,
            )

            ai_guess = response["choices"][0]["message"]["content"].strip()

            # Loop again to find the category (`key`) for this item
            for key, items in inventory.items():
                if ai_guess in items:
                    item_to_drop = ai_guess
                    break

        except Exception as e:
            print(f"AI fallback failed: {e}")

    # === The rest of your function continues ===
    if not item_to_drop:
        print(f"You don't have anything in your inventory matching '{player_input}'.")
        return None, None

    if "dollars" in item_to_drop.lower():
        print("You cannot drop money.")
        return None, None
    # Remove the item from the player's inventory
    inventory[key].remove(item_to_drop)

    if item_to_drop.lower() == "lantern":
        torch_duration -= 20

    if item_to_drop.lower() == "phaser" and "phaser" not in [weapon.lower() for weapon in inventory["hands"]]:
        if "Shooting" in stats["Selected Skills"]:
            stats["Combat Skill"] -= 2
            print("You lost 2 combat skill for dropping the weapon you are skilled in.")

    if item_to_drop.lower() == "laser sword" and item_to_drop.lower() not in [weapon.lower() for weapon in inventory["hands"]]:
        stats["Combat Skill"] -= 8
        print("You lost 8 combat skill.")
    if stats.get("Melee") and item_to_drop.lower() == stats.get("Melee", "").lower():
        if not any(weapon.lower() == item_to_drop.lower() for weapon in inventory["hands"]):
            stats["Combat Skill"] -= 2
            print("You lost 2 combat skill due to discarding your weapon with Weaponskill.")
        else:
            print("You still have another weapon with Weaponskill equipped, no additional Combat Skill penalty.")

    if key == "hands" and not inventory["hands"]:  # If hands are now empty
        stats["Combat Skill"] -= 4
        print("You are unarmed! Combat Skill reduced by 4.")

    if item_to_drop.lower() == "space suit" or item_to_drop.lower() == "helmet":
        if current_room in [534, 506, 501, 596, 597, 510, 511, 512, 513, 514, 515, 516, 518, 519, 520, 521, 522, 523, 524, 526, 527, 528, 530, 531, 533, 536, 549, 552, 555, 584, 594, 595, 601, 603]:
            print_paragraph("You have exposed yourself to the great Martian outdoors, but without your space suit and helmet. Within seconds, you are killed by the atmospheric pressure.")
            input()  # Wait for the player to press Enter
            display_image("dead.png")
            exit()
    # Debug: Log after removal
    

    # Add the original-cased item to the room's dropped_items
    rooms[str(current_room)].setdefault("dropped_items", []).append(item_to_drop)

    # Update the room's alt_description
    #dropped_items = ", ".join(rooms[str(current_room)]["dropped_items"])
    #rooms[str(current_room)]["alt_description"] = (
    #    rooms[str(current_room)]["alt_description"] + f" Items on the floor: {dropped_items}"
    #)

    print(f"You dropped {item_to_drop}.")
    return item_to_drop, key

def drink_healing_potion():
    """Consume a healing potion to restore endurance."""
    if "Healing Potion" in inventory["backpack"]:
        inventory["backpack"].remove("Healing Potion")  # Remove the potion from inventory
        healed_points = min(4, stats["max_endurance"] - stats["current_endurance"])  # Calculate actual healing
        stats["current_endurance"] += healed_points
        print(f"You drink a Healing Potion and restore {healed_points} endurance points.")
        print(f"Your current endurance is now {stats['current_endurance']}/{stats['max_endurance']}.")
    else:
        print("You do not have any Healing Potions.")

def use_medical_kit():
    global infected
    """Use a medical kit to restore endurance."""
    if "Medical Kit" in inventory["backpack"]:
        inventory["backpack"].remove("Medical Kit")  # Remove the potion from inventory
        healed_points = min(3, stats["max_endurance"] - stats["current_endurance"])  # Calculate actual healing
        stats["current_endurance"] += healed_points
        if infected:
            print("You are no longer eenfected.")
        infected = False
        print(f"You use the medical kit and restore {healed_points} health points.")
        print(f"Your current health is now {stats['current_endurance']}/{stats['max_endurance']}.")
    else:
        print("You do not have a medical kit.")

def eat_laumspur():
    """Consume a healing potion to restore endurance."""
    if "Laumspur" in inventory["backpack"]:
        inventory["backpack"].remove("Laumspur")  # Remove the potion from inventory
        healed_points = min(3, stats["max_endurance"] - stats["current_endurance"])  # Calculate actual healing
        stats["current_endurance"] += healed_points
        print(f"You eat a meal of Laumspur and restore {healed_points} endurance points.")
        print(f"Your current endurance is now {stats['current_endurance']}/{stats['max_endurance']}.")
        if stats["hunger_counter"] > 0:
        # Reset hunger counter
            stats["hunger_counter"] -= 1

        # Restore maximum endurance and adjust current endurance accordingly
            stats["max_endurance"] += 3
            stats["current_endurance"] += 3 

            print(f"Your hunger is reduced. Maximum endurance restored to {stats['max_endurance']}.")
            print(f"Your current endurance is now {stats['current_endurance']}.")
        else:
            print("You feel full.")
    else:
        print("You do not have any Laumspur.")

def look_map():
        display_image("map.jpg")

def read_scroll():
    """Allows the player to read a message if they have one in their tunic."""
    if "Scroll" in inventory["backpack"]:
        print_paragraph("There are 6 lines of strange script written on an animal skin. The message is in an alien language you do not understand.")
    else:
        print("You do not have a scroll in your tunic to read.")

def combat_pick_up(current_room, player_input):
    """Picks up an item from the room."""
    normalized_input = player_input.strip().lower()  # Normalize input
    room_items = rooms[str(current_room)].get("dropped_items", [])
    item_to_pick = None

    # Debug: Log normalized input and room items
    

    # Search for an item in the room's dropped items that matches the input
    for item in room_items:
        if re.sub(r'\d+', '', item.lower()).strip() in re.sub(r'\d+', '', normalized_input).strip():
            item_to_pick = item  # Preserve the original case
            break

    if not item_to_pick:
        
        return None, None

    # Debug: Confirm the item found
    

    # Dynamically determine the item's category
    category = None
    if item_to_pick.lower() in ["meal", "spirits", "blindfold", "waterproof radio", "lantern", "green fruit", "red fruit", "tarp", "air canister", "salt", "rock", "medical kit", "clay", "blanket", "energy cell", "book", "inhaler", "red wire", "putty", "stimpack", "vial", "replicated meal", "key card", "message", "brain"]:  # Backpack items
        category = "backpack"
    elif item_to_pick.lower() in ["wrench", "laser sword", "brass knuckles", "sledgehammer", "knife", "phaser"]:  # Hands items
        category = "hands"
    elif item_to_pick.lower() in ["helmet"]:  # Head items
        category = "head"
    elif item_to_pick.lower() in ["space suit", "surgeon cloak", "guard uniform"]:  # Chest items
        category = "chest"
    elif "dollars" in item_to_pick.lower():  # dollar
        category = "wallet"
    elif item_to_pick.lower() in ["map", "watch", "silver egg", "obsidian egg", "zosma drone"]:  # Tunic items
        category = "tunic"

    # Debug: Confirm the determined category
    

    if not category:
        print(f"{item_to_pick} cannot be picked up.")
        return

    # Limit checks for different categories
    if category == "backpack" and len(inventory["backpack"]) >= BACKPACK_LIMIT:
        print("Your backpack is full! You cannot pick up this item.")
        return
    elif category == "hands" and len(inventory["hands"]) >= HANDS_LIMIT:
        print("Your hands are full! You cannot pick up this weapon.")
        return
    elif category == "head" and len(inventory["head"]) >= HEAD_LIMIT:
        print("You are already wearing a helmet. You cannot carry another.")
        return
    elif category == "chest" and len(inventory["chest"]) >= CHEST_LIMIT:
        print("You are already wearing armor. You must remove it first.")
        return
    elif category == "wallet": #and "dollars" in item_to_pick.lower():
        
        # Find all dollars items in the room's dropped items
        total_dollars = 0
        for item in room_items[:]:  # Use a copy of the list to avoid modification during iteration
            if "dollars" in item.lower():
                dollars_amount = int(item.split()[0])  # Extract the dollars amount
                total_dollars += dollars_amount
                room_items.remove(item)  # Remove the item from the room after pickup

        # Check if the player can carry all the dollars
            if inventory["wallet"]["Dollars"] + total_dollars > WALLET_LIMIT:
                print(f"Your belt pouch is full! You can only carry {WALLET_LIMIT - inventory['wallet']['Dollars']} more dollars.")
                return
            else:
                inventory["wallet"]["Dollars"] += total_dollars
                print(f"You picked up {total_dollars} dollars. You now have {inventory['wallet']['Dollars']} dollars.")
                return
        else:
            # Handle the case where the player specifies the exact amount
            amount = int(item_to_pick.split()[0])  # Extract the dollars amount
            if inventory["wallet"]["Dollars"] + amount > WALLET_LIMIT:
                print("Your belt pouch is full! You cannot carry more dollars.")
                return
            inventory["wallet"]["Dollars"] += amount
            print(f"You picked up {amount} dollars. You now have {inventory['wallet']['Dollars']} dollars.")
            return

    # Add the item to the correct inventory category
    

    if category == "hands" and len(inventory["hands"]) == 1:  # If hands were empty
        stats["Combat Skill"] += 4
        print("You are armed again! Combat Skill increased by 4.")

    if item_to_pick.lower() == "chainmail waistcoat":
        stats["max_endurance"] += 4
        stats["current_endurance"] += 4
        print("You regained 4 maximum endurance.")
    
    elif stats.get("Melee") and item_to_pick.lower() == stats.get("Melee", "").lower():
        if item_to_pick.lower() not in [weapon.lower() for weapon in inventory["hands"]]:
            stats["Combat Skill"] += 2
            print("You regained 2 combat skill by equipping your weapon with Weaponskill.")
        else:
            print("You already have this weapon equipped. No additional Combat Skill bonus.")
    elif item_to_pick.lower() == "silver egg":
        
        print_paragraph("The whispery voice of the Zosma fills your ears once again. They tell you that you have attained the power of time travel. Type 'use silver egg' to save your progress. You can quit the game and come back to the same spot later.")

    # Remove the item from the room's dropped_items
    room_items.remove(item_to_pick)
    rooms[str(current_room)]["dropped_items"] = room_items

    # Update the room's alt_description
    if room_items:
        dropped_items = ", ".join(room_items)
        rooms[str(current_room)]["alt_description"] = (
            rooms[str(current_room)]["alt_description"] + f" Items on the floor: {dropped_items}"
        )
    else:
        rooms[str(current_room)]["alt_description"] = rooms[str(current_room)]["description"]

    print(f"You picked up {item_to_pick}.")
    
    return item_to_pick, category 

def get_all(current_room, player_input):
    done = False
    global inventory
    global torch_duration
    room_items = rooms[str(current_room)].get("dropped_items", [])
    if room_items == []:
        print("There is nothing to pick up.")
    while len(room_items) > 0:
        for item in room_items:
            if len(inventory["hands"]) > 1:
                if item in ["Wrench", "Laser sword", "Knife", "Sledgehammer", "Brass Knuckles", "Phaser"]:
                    done = True
                    print("Your hands are full.")
                    break
            if len(inventory["chest"]) > 0:
                if item in ["Space Suit", "Guard Uniform"]:
                    done = True
                    print("You are already wearing armor.")
                    break
            
            if len(inventory["backpack"]) > 7:
                if item in ["Meal", "Spirits", "Blindfold", "Waterproof Radio", "Lantern", "Green Fruit", "Red Fruit", "Tarp", "Air Canister", "Salt", "Rock", "Medical Kit", "Clay", "Blanket", "Energy Cell", "Book", "Inhaler", "Red Wire", "Putty", "Stimpack", "Vial", "Replicated Meal", "Key Card", "Message", "Brain"]:
                    done = True
                    print("Your backpack is full.")
                    break
            if len(inventory["head"]) > 0:
                if item == "Helmet":
                    done = True
                    print("You are already wearing a helmet.")
                    break
            pick_up_item(current_room, item)
            
        if done:
            break
        

def pick_up_item(current_room, player_input):
    global torch_duration
    """Picks up an item from the room."""
    normalized_input = player_input.strip().lower()  # Normalize input
    room_items = rooms[str(current_room)].get("dropped_items", [])
    item_to_pick = None
    

    # Debug: Log normalized input and room items
    

    # Search for an item in the room's dropped items that matches the input
    for item in room_items:
        if re.sub(r'\d+', '', item.lower()).strip() in re.sub(r'\d+', '', normalized_input).strip():
            item_to_pick = item  # Preserve the original case
            break

    if not item_to_pick and use_ai:  # Fallback to AI if no match found and AI is enabled
        try:
            system_prompt = {
                "role": "system",
                "content": (
                    "You are an assistant in a text adventure game. The player is trying to pick up an item. "
                    "Based on the list of items available in the room and the player's input, "
                    "determine which item they most likely meant. "
                    "Respond ONLY with the exact item name from the list. "
                    "If no clear match exists, respond with 'none'."
                )
            }

            user_prompt = {
                "role": "user",
                "content": (
                    f"Items available in the room: {', '.join(room_items)}\n"
                    f"Player input: {player_input}"
                )
            }

            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",  # or "gpt-4", or any supported model
                messages=[system_prompt, user_prompt],
                temperature=0.4,
                max_tokens=20,
            )

            ai_guess = response["choices"][0]["message"]["content"].strip()

            if ai_guess.lower() != "none" and ai_guess in room_items:
                item_to_pick = ai_guess

        except Exception as e:
            print(f"AI fallback failed: {e}")

    if not item_to_pick:
        print("You cannot take that.")
        return None, None

    # Debug: Confirm the item found
    

    # Dynamically determine the item's category
    category = None
    if item_to_pick.lower() in ["meal", "spirits", "blindfold", "waterproof radio", "lantern", "green fruit", "red fruit", "tarp", "air canister", "salt", "rock", "medical kit", "clay", "blanket", "energy cell", "book", "inhaler", "red wire", "putty", "stimpack", "vial", "replicated meal", "key card", "message", "brain"]:  # Backpack items
        category = "backpack"
    elif item_to_pick.lower() in ["wrench", "laser sword", "knife", "sledgehammer", "brass knuckles", "phaser"]:  # Hands items
        category = "hands"
    elif item_to_pick.lower() in ["helmet"]:  # Head items
        category = "head"
    elif item_to_pick.lower() in ["space suit", "surgeon cloak", "guard uniform"]:  # Chest items
        category = "chest"
    elif "dollars" in item_to_pick.lower():  # dollars                          
        category = "wallet"
    elif item_to_pick.lower() in ["map", "watch", "silver egg", "obsidian egg", "zosma drone"]:  # Tunic items
        category = "tunic"

    # Debug: Confirm the determined category
    

    if not category:
        print(f"{item_to_pick} cannot be picked up.")
        return

    # Limit checks for different categories
    if category == "backpack" and len(inventory["backpack"]) >= BACKPACK_LIMIT:
        print("Your backpack is full! You cannot pick up this item.")
        return None, None
    elif category == "hands" and len(inventory["hands"]) >= HANDS_LIMIT:
        print("Your hands are full! You cannot pick up this weapon.")
        return None, None
    elif category == "head" and len(inventory["head"]) >= HEAD_LIMIT:
        print("You are already wearing a helmet. You cannot carry another.")
        return None, None
    elif category == "chest" and len(inventory["chest"]) >= CHEST_LIMIT:
        print("You are already wearing armor. You must remove it first.")
        return None, None
    elif category == "wallet":
        # Find all dollars items in the room's dropped items
        total_dollars = 0
        for item in room_items[:]:  # Use a copy of the list to avoid modification during iteration
            if "dollars" in item.lower():
                dollars_amount = int(item.split()[0])  # Extract the dollars amount
                total_dollars += dollars_amount
                room_items.remove(item)  # Remove the item from the room after pickup

        rooms[str(current_room)]["dropped_items"] = room_items

        # Check if the player can carry all the dollars
        if inventory["wallet"]["Dollars"] + total_dollars > WALLET_LIMIT:
            print(f"Your belt pouch is full! You can only carry {WALLET_LIMIT - inventory['wallet']['Dollars']} more dollars.")
            return
        else:
            inventory["wallet"]["Dollars"] += total_dollars
            print(f"You picked up {total_dollars} dollars. You now have {inventory['wallet']['Dollars']} dollars.")
            return
        
                
    # Add the item to the correct inventory category
    

    if category == "hands" and len(inventory["hands"]) == 0:  # If hands were empty
        stats["Combat Skill"] += 4
        print("You are armed again! Combat Skill increased by 4.")

    if item_to_pick.lower() == "phaser" and "phaser" not in [weapon.lower() for weapon in inventory["hands"]]:
        if "Shooting" in stats["Selected Skills"]:
            stats["Combat Skill"] += 2
            print("Your mastery of shooting enhances your skill with the Phaser. Combat Skill increased by 2!")
            print(f"New Combat Skill: {stats['Combat Skill']}")

    if item_to_pick.lower() == "laser sword" and item_to_pick.lower() not in [weapon.lower() for weapon in inventory["hands"]]:
        stats["Combat Skill"] += 8
        print("You gain 8 combat skill for using this immensely powerful weapon.")
    if stats.get("Melee") and item_to_pick.lower() == stats.get("Melee", "").lower():
        if item_to_pick.lower() not in [weapon.lower() for weapon in inventory["hands"]]:
            stats["Combat Skill"] += 2
            print("You regained 2 combat skill by equipping your weapon with Weaponskill.")
        else:
            print("You already have this weapon equipped. No additional Combat Skill bonus.")

    if item_to_pick.lower() == "lantern":
        torch_duration += 20
    
    elif item_to_pick.lower() == "silver egg":
        
        print_paragraph("The whispery voice of the Zosma fills your ears once again. They tell you that you have attained the power of time travel. Type 'use silver egg' to save your progress. You can quit the game and come back to the same spot later.")

    inventory[category].append(item_to_pick)

    # Remove the item from the room's dropped_items
    room_items.remove(item_to_pick)
    rooms[str(current_room)]["dropped_items"] = room_items

    # Update the room's alt_description
    #if room_items:
    #    dropped_items = ", ".join(room_items)
    #    rooms[str(current_room)]["alt_description"] = (
    #        rooms[str(current_room)]["alt_description"] + f" Items on the floor: {dropped_items}"
    #    )
    #else:
    #    rooms[str(current_room)]["alt_description"] = rooms[str(current_room)]["description"]
    
    print(f"You picked up {item_to_pick}.")
    if item_to_pick.lower() == "space suit":
        print("Space Suit equipped.")
        if "Helmet" not in inventory["head"] and "Helmet" in room_items:
            inventory["head"].append("Helmet")
            print("Helmet equipped.")
            room_items.remove("Helmet")
    if item_to_pick.lower() == "helmet":
        print("Helmet equipped.")
        if "Space Suit" not in inventory["chest"] and "Space Suit" in room_items and "Guard Uniform" not in inventory["chest"]:
            inventory["chest"].append("Space Suit")
            print("Space Suit equipped.")
            room_items.remove("Space Suit")
    if item_to_pick.lower() == "guard uniform":
        print("Guard Uniform equipped.")
    if "pickup_redirect" in rooms[str(current_room)]:
        redirect = rooms[str(current_room)]["pickup_redirect"]
        if item_to_pick and item_to_pick.lower() == redirect["item"].lower():
            return redirect["destination"]
            
    return item_to_pick, category

def resolve_combat_round(combat_ratio, player_has_initiative, player_stats, enemy_endurance):
    """Resolve a single round of combat."""
    # Determine combat results table range
    if combat_ratio <= -11:
        table_key = "ratio_-11_or_less"
    elif -10 <= combat_ratio <= -9:
        table_key = "ratio_-10_to_-9"
    elif -8 <= combat_ratio <= -7:
        table_key = "ratio_-8_to_-7"
    elif -6 <= combat_ratio <= -5:
        table_key = "ratio_-6_to_-5"
    elif -4 <= combat_ratio <= -3:
        table_key = "ratio_-4_to_-3"
    elif -2 <= combat_ratio <= -1:
        table_key = "ratio_-2_to_-1"
    elif combat_ratio == 0:
        table_key = "ratio_0"
    elif 1 <= combat_ratio <= 2:
        table_key = "ratio_1_to_2"
    elif 3 <= combat_ratio <= 4:
        table_key = "ratio_3_to_4"
    elif 5 <= combat_ratio <= 6:
        table_key = "ratio_5_to_6"
    elif 7 <= combat_ratio <= 8:
        table_key = "ratio_7_to_8"
    elif 9 <= combat_ratio <= 10:
        table_key = "ratio_9_to_10"
    else:  # combat_ratio >= 11
        table_key = "ratio_11_or_more"

    # Roll for results
    roll = random.randint(0, 9)
    print(f"Combat Roll: {roll}")

    # Get damage from the table
    damage_to_enemy, damage_to_player = combat_results_table[table_key][roll]
    if damage_to_enemy == 99 or damage_to_player ==99:
        print("Critical hit!")
    # If the player has initiative and the enemy's endurance drops to 0 or below, negate enemy damage
    if player_has_initiative and enemy_endurance - damage_to_enemy <= 0:
        damage_to_player = 0  # Enemy dies before it can attack

    return damage_to_player, damage_to_enemy

def display_inventory():
    """Display the player's inventory."""
    print("\nYour Inventory:")
    print(f"Backpack ({len(inventory['backpack'])}/{BACKPACK_LIMIT}): {', '.join(inventory['backpack'])}")
    print(f"Chest: {', '.join(inventory['chest'])}")
    print(f"Head: {', '.join(inventory['head'])}")
    print(f"Hands ({len(inventory['hands'])}/{HANDS_LIMIT}): {', '.join(inventory['hands'])}")
    print(f"Wallet: {inventory['wallet']['Dollars']} dollars")
    print(f"Tunic: {', '.join(inventory['tunic']) if inventory['tunic'] else 'Empty'}")

def check_for_inventory_command(player_input):
    """Check if the player input is 'inventory' and display the inventory."""
    if player_input.strip().lower() == "inventory":
        display_inventory()
        return True  # Indicate that the inventory command was handled
    return False

def check_for_character_command(player_input):
    """Check if the player input is 'character' and display the character stats."""
    if player_input.strip().lower() == "character":
        print(f"\nCombat Skill: {stats['Combat Skill']}")
        print(f"Health: {stats['current_endurance']}/{stats['max_endurance']}")
        print(f"Selected Skills: {', '.join(stats['Selected Skills'])}")
        return True  # Indicate that the character command was handled
    return False

def add_item(item):
    """Add an item to the appropriate inventory section."""
    category = available_items[item]

    if item == "Two Meals":  # Special handling for 2 Meals
        if len(inventory["backpack"]) + 2 <= BACKPACK_LIMIT:
            inventory["backpack"].extend(["Meal", "Meal"])
            print(f"Two Meals added to your backpack.")
            calculate_combat_skill()
        else:
            print("Your backpack does not have enough space for Two Meals!")
        return  # Exit the function after handling "Two Meals"
    
    if category == "backpack":
        if len(inventory["backpack"]) < BACKPACK_LIMIT:
            inventory["backpack"].append(item)
            print(f"{item} added to your backpack.")
            calculate_combat_skill()
        else:
            print(f"Your backpack is full! You cannot carry {item}.")
    elif category == "chest":
        if len(inventory["chest"]) < CHEST_LIMIT:
            inventory["chest"].append(item)
            print(f"{item} is now worn.")
            calculate_combat_skill()
            if item == "Chainmail Waistcoat":
                stats["max_endurance"] += 4
                stats["current_endurance"] += 4
                print("Your maximum endurance has increased by 4 points!")
        else:
            print(f"You are already wearing armor. Remove it first.")
    elif category == "head":
        if len(inventory["head"]) < HEAD_LIMIT:
            inventory["head"].append(item)
            print(f"{item} is now worn.")
            calculate_combat_skill()
            if item == "Helmet":
                stats["max_endurance"] += 2
                stats["current_endurance"] += 2
                print("Your maximum endurance has increased by 2 points!")
        else:
            print(f"You are already wearing a helmet. Remove it first.")
    elif category == "hands":
        if len(inventory["hands"]) < HANDS_LIMIT:
            inventory["hands"].append(item)
            print(f"{item} equipped in your hands.")
            calculate_combat_skill()
                
        else:
            print(f"Your hands are full! You must unequip a weapon to carry {item}.")
    elif category == "wallet":
        amount = int(item.split()[0])  # Extract the dollars amount
        if inventory["wallet"]["Dollars"] + amount <= WALLET_LIMIT:
            inventory["wallet"]["Dollars"] += amount
            print(f"{amount} dollars added to your belt pouch.")
            calculate_combat_skill()
        else:
            print(f"Your belt pouch cannot hold more than {WALLET_LIMIT} dollars.")
    elif category == "tunic":
        inventory["tunic"].append(item)
        print(f"{item} procured.")

# Load rooms from a JSON file
with open("spacemission.json", "r") as file:
    rooms = json.load(file)

def roll_stats():
    """Roll stats for the player."""
    return {
        "Endurance": random.randint(10, 19),
        "Combat Skill": random.randint(20, 29),
    }

def assign_weaponskill():
    """Assign a random Weaponskill with weighted probabilities."""
    weapon_types = [
        "Brass Knuckles", "Knife", "Wrench", "Laser Sword", "Sledgehammer"
    ]
    # Weights: 1/10 for each except Sword (2/10)
    weights = [1, 1, 1, 1, 1]

    # Randomly select a weapon type based on the weights
    chosen_weapon = random.choices(weapon_types, weights=weights, k=1)[0]
    return chosen_weapon

def choose_skills():
    """Let the player choose skills."""
    available_skills = ["Melee", "Stealth", "Medicine", "Lock Picking", "Disarm Device", "Pilot", "Shooting", "Animal Kinship", "Perception", "Repair"]
    chosen_skills = []
    weaponskill_selected = False
    print_paragraph("\nYou had a particular part to play in this mission. Because of your outstanding skills, you were selected to man the reconnaissance shuttle. What skills were these?")
    for i, skill in enumerate(available_skills, 1):
        print(f"{i}. {skill}")
    choice = ""
    while len(chosen_skills) < 5:
        try:
            choice = (input(f"Pick a skill (1-{len(available_skills)}): "))
            choice = int(choice)
            if 1 <= choice <= len(available_skills):
                skill = available_skills[choice - 1]
                if skill in chosen_skills:
                    print("You already chose that skill.")
                elif skill == "Melee":
                    if not weaponskill_selected:
                        # Assign a specific weapon to the Weaponskill
                        specific_weaponskill = assign_weaponskill()
                        chosen_skills.append(f"Melee ({specific_weaponskill})")
                        stats["Melee"] = specific_weaponskill
                        weaponskill_selected = True
                        print(f"You selected: Melee ({specific_weaponskill})")
            
                
                    else:
                        print("You have already selected Melee.")
                else:
                    chosen_skills.append(skill)
                    print(f"You selected: {skill}")
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            choice = choice.strip(" ")
            choice = choice.title()
            
            if choice in available_skills:
                if choice in chosen_skills:
                    print("You already chose that skill.")
                elif choice == "Melee":
                    if not weaponskill_selected:
                        # Assign a specific weapon to the Weaponskill
                        specific_weaponskill = assign_weaponskill()
                        chosen_skills.append(f"Melee ({specific_weaponskill})")
                        stats["Melee"] = specific_weaponskill
                        weaponskill_selected = True
                        print(f"You selected: Melee ({specific_weaponskill})")
            
                
                    else:
                        print("You have already selected Melee.")
                else:
                    chosen_skills.append(choice)
                    print(f"You selected: {choice}")
            else:
                print("Please enter the number or the name of the skill")
    
    return chosen_skills

def level_up():
    """Allow the player to choose one additional skill when leveling up."""
    available_skills = ["Melee", "Stealth", "Medicine", "Lock Picking", "Disarm Device", "Pilot", "Shooting", "Animal Kinship", "Perception", "Repair"]

    # Exclude already chosen skills
    current_skills = stats["Selected Skills"]
    remaining_skills = [skill for skill in available_skills if skill not in current_skills and not skill.startswith("Melee")]

    # If player previously selected Melee, they cannot select it again
    melee_already_selected = any(skill.startswith("Melee") for skill in current_skills)
    if not melee_already_selected:
        remaining_skills.append("Melee")  # Allow Melee selection again

    print_paragraph("\nYou have gained experience and can now choose an additional skill to enhance your abilities.")
    
    # Display remaining skills
    for i, skill in enumerate(remaining_skills, 1):
        print(f"{i}. {skill}")

    while True:
        try:
            choice = int(input(f"Pick an additional skill (1-{len(remaining_skills)}): "))
            if 1 <= choice <= len(remaining_skills):
                skill = remaining_skills[choice - 1]

                if skill == "Melee":
                    if melee_already_selected:
                        print("You have already chosen Melee before. Pick a different skill.")
                        continue
                    else:
                        # Assign a specific weapon to the Melee skill
                        specific_weaponskill = assign_weaponskill()
                        current_skills.append(f"Melee ({specific_weaponskill})")
                        stats["Melee"] = specific_weaponskill
                        print(f"You selected: Melee ({specific_weaponskill})")
                else:
                    current_skills.append(skill)
                    print(f"You selected: {skill}")

                stats["Selected Skills"] = current_skills  # Update the player's skill list
                return  # Exit the function after selecting the skill

            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a number.")

def character_creation():
    """Character creation process."""
    print_paragraph("\nFor decades, the Mars Colonization Program was thought of as science fiction. Now, in 2045, it has finally become a reality. Since the formal abolition of NASA 10 years prior, the Space Z Corporation has been aggressively expanding its monopoly of the space exploration industry. Under the leadership of its CEO, Elron Marsh, the corporation has set up special young pioneer’s camps, which recruit only the top performing students to begin the daunting physical and mental training required to be a space pioneer.")
    print_paragraph("\nEver since you were young, you looked up at the sky with dreams of one day seeing the solar system. With unwavering determination, you completed high school, graduating at the top of your class, and got accepted into the Humboldt Pioneer Camp. After 1 year of training in Mars simulated conditions, your cohort has been selected to set up the first Mars outpost.")
    print_paragraph("\nOn October 7th, you and a crew of 251 trained youths were assigned to man the U. S. S. Wilco, the first nuclear powered ship to be allowed in space. With climatic conditions on earth worsening, the president has abolished all hitherto existing environmental regulations regarding nuclear power, including the prohibition against launching nukes into space. As your crew was preparing to board, the president gave a rousing speech, reminding you all that “The hope of the nation’s future lies with its youth. Your country is counting on you to find a new home for the American race.” With patriotic tears streaming down your face, you give one last salute, before leaving the planet you have called home all your life.")
     
    while True:
        stats["Endurance"] = random.randint(20, 29)
        stats["Combat Skill"] = random.randint(10, 19)
        

        reroll = input("Type 'start' to begin character creation.").lower()
        reroll = reroll.lower()
        reroll = reroll.strip(" ")
        reroll = reroll.strip("'")
        reroll = reroll.strip('"')
        
        if reroll == "start":
            break

    stats["max_endurance"] = stats["Endurance"]  # Maximum endurance
    stats["current_endurance"] = stats["max_endurance"]

    skills = choose_skills()
    stats["Selected Skills"] = skills  # Store the skills in stats
    stats["Melee"] = None
    for skill in skills:
        if skill.startswith("Melee"):
            stats["Melee"] = skill.split("(")[1].strip(")")

    # Choose one starting item
    random_item = random.choice(list(available_items.keys()))
    calculate_combat_skill()
    # Confirm character
    print("\nYour character is ready!")
    print(f"Selected Skills: {', '.join(stats['Selected Skills'])}")
    display_inventory()

    input("\nPress Enter to start your adventure...")
    return stats

import random
roll = random.randint(1, 20)
print(f"The computer rolled: {roll}")

def handle_random_loss_event():
    """Randomly removes an item from the player's backpack, or a weapon if the backpack is empty."""
    if inventory["backpack"]:
        # Randomly remove an item from the backpack
        lost_item = random.choice(inventory["backpack"])
        inventory["backpack"].remove(lost_item)
        print(f"You lost {lost_item} from your backpack!")
    elif inventory["hands"]:
    # Randomly remove a weapon if the backpack is empty
        lost_weapon = random.choice(inventory["hands"])
        inventory["hands"].remove(lost_weapon)
        print(f"You lost your weapon: {lost_weapon}!")

    # Check if the lost weapon matches Weaponskill
        if stats.get("Melee") and stats.get("Melee") == lost_weapon:
            # Only reduce Combat Skill if no other matching weapon remains equipped
            if not any(weapon.lower() == lost_weapon.lower() for weapon in inventory["hands"]):
                stats["Combat Skill"] -= 2
                print("You discarding your weapon with Weaponskill.")
            else:
                print("You still have another weapon with Weaponskill equipped, no Combat penalty.")

    # Adjust Combat Skill only if hands are now empty
        if not inventory["hands"]:
            stats["Combat Skill"] -= 4
            print("You are unarmed!")
    else:
        # Nothing to lose
        print("You have nothing left to lose.")

def roll_dice():
    """Roll a 1d20 and return the result."""
    return random.randint(1, 20)

def about():
    print_paragraph("Welcome to Space Adventure 2045! It is a text based choose your own adventure game. Author: Benjamin Knob, Artist: Fader Lauderdalean, Playtesters: Tim Knob, Joseph Knob, Jess Knob, Barry Knob, Susan Knob, Joyce David, Kevin Knob, Fader Lauderdalean, Michael Marubio. Please see the readme for more info.")

def handle_random_event(current_room):
    """Handle random events if defined for the room."""
    random_event = rooms[str(current_room)].get("random_event")
    if random_event:
        roll = roll_dice()
        print(f"\nYou roll a 1d20: {roll}")
        # Determine the room based on the roll
        for roll_range, next_room in random_event.items():
            low, high = map(int, roll_range.split("-"))
            if low <= roll <= high:
                
                return next_room
    return current_room  # No random event, stay in the same room

def handle_choice(current_room):
    global elixer_active
    """Handle the player's choice and move them to the next room if valid."""
    room_data = rooms[str(current_room)]

    # Prepare the valid choices to display
    valid_choices = {choice: details for choice, details in room_data["choices"].items()}
    
    # Add global choices available in any room
    global_choices = {
        "drop": "Drop an item from your inventory.",
        
        "suit up": "Pick up and equip both the space suit and helmet.",
        "get all": "Pick up every item in the room.",
        "pick up": "Pick up an item from the floor.",
        "take": "Pick up an item from the floor.",
        "inventory": "Check your inventory.",
        "character": "View your character stats.",
        "use medical kit": "Use a medical kit to restore health points.",
        "eat meal": "Consume a meal to reduce hunger.",
        "eat green fruit": "Consume a pear to reduce hunger.",
        "eat red fruit": "Consume the red fruit.",
        "turn on lantern": "Light a lantern if you have one.",
        "turn off lantern": "Turn off the lantern to save power.",
        "look at watch": "Look at your watch to get the time.",
        "use silver egg": "Use the silver egg to save your game.",
        "save game": "Use the silver egg to save your game.",
        "use energy cell": "Use energy cell to fully charge phaser.",
        "examine phaser": "Check the current energy or ammo level on the phaser.",
        "set phaser to stun": "Sets phaser to the stun setting.",
        "set phaser to medium": "Sets phaser to the medium setting.",
        "set phaser to kill": "Sets phaser to the kill setting.",
        "read book": "Read the book in your inventory",
        "read message": "Read the message in your inventory",
        "examine vial": "Examine the vial of red liquid you found in the crewman's quarters.",
        "drink vial": "Drink the vial of red liquid you found in the crewman's quarters.",
        "drink spirits": "Drink a sip of the alcoholic spirits the player has in his inventory.",
        "eat replicated meal": "Eat the meal you got from the ship's replicater.",
        "open obsidian egg": "Open the mysterious obsidian egg that the player has in his inventory.",
        "use obsidian egg": "Use the mysterious obsidian egg that the player has in his inventory.",
        "use zosma drone": "Use the organic insect drone that the player has in his inventory.",
    }

    #Remove the hashtags to activate
    #print("Exits:")
    #for choice in valid_choices:
    #    print(f" - {choice}")
    
    

    # Combine room-specific choices with global choices
    all_choices = {**valid_choices, **{k.lower(): v for k, v in global_choices.items()}}

    ai_response_counters.setdefault(current_room, 0)
    ai_condition = room_data.get("ai_trigger_condition")
    
    while True:
        player_input = input("\nWhat do you want to do? ").lower()

        # Handle specific global actions explicitly
        if player_input.startswith("drop") or player_input.startswith("put down") or player_input.startswith("get rid of"):
            # Extract the item name after "drop"
            drop_item(current_room, player_input)
            continue
        elif player_input.startswith("pick up") or player_input.startswith("take") or player_input.startswith("get") or player_input.startswith("put on") or player_input.startswith("equip") or player_input.startswith("don"): 
            # Extract the item name after "pick up"
            if "off" in player_input and "take" in player_input:
                drop_item(current_room, player_input)
                continue
            if " all" in player_input:
                get_all(current_room, player_input)
                continue
            item_name = player_input[4:].strip()
            if item_name:
                        
                result = pick_up_item(current_room, item_name)
                if isinstance(result, int):  # If it returned a room number
                    return result
                
            continue
        elif player_input == "use medical kit":
            use_medical_kit()
            continue
        elif player_input == "about":
            about()
            continue
        elif player_input == "get all":
            get_all(current_room, player_input)
            continue
        elif player_input == "use stimpack":
            consume_alether_potion()
            continue
        elif player_input == "eat laumspur":
            eat_laumspur()
            continue
        elif player_input == "suit up":
            if "Space Suit" not in inventory["chest"]:
                pick_up_item(current_room, "space suit")
            if "Helmet" not in inventory["head"]:
                pick_up_item(current_room, "helmet")
            if "Space Suit" in inventory["chest"] and "Helmet" in inventory["head"]:
                print("You are suited up.")
            continue    
        elif player_input == "examine vial":
            examine_vial()
            continue
        elif player_input == "drink vial":
            drink_vial()
            continue
        elif player_input == "open obsidian egg":
            open_obsidian_egg()
            continue
        elif player_input == "use obsidian egg":
            use_obsidian_egg()
            continue
        elif player_input == "drink spirits":
            drink_spirits()
            continue
        elif player_input == "eat replicated meal":
            eat_replicated_meal()
            continue
        elif player_input == "read book":
            read_book()
            continue
        elif player_input == "read message":
            read_message()
            continue
        elif player_input == "use zosma drone":
            use_zosma_drone()
            if current_room == 354:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 356
            elif current_room in [360, 390, 574, 575]:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 605
            elif current_room == 400:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 403
            elif current_room == 421:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 428
            elif current_room == 442:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 444
            elif current_room == 447:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 454
            elif current_room == 488:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 489
            elif current_room in [492, 493]:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 487
            elif current_room == 590:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("It flies towards your adversary.")
                    return 607
            else:
                if elixer_active and "Zosma Drone" in inventory["tunic"]:
                    print("The drone has no use here.")
                    continue
            continue
        elif player_input == "use energy cell":
            use_energy_cell()
            continue
        elif player_input == "set phaser to stun":
            set_phaser_stun()
            continue
        elif player_input == "set phaser to medium":
            set_phaser_medium()
            continue
        elif player_input == "set phaser to kill":
            set_phaser_kill()
            continue
        elif player_input == "examine phaser":
            examine_phaser()
            continue
        elif player_input == "use silver egg" or player_input == "save game":
            use_silver_egg(current_room)
            continue
        
        elif player_input == "inventory":
            display_inventory()
            continue
        elif player_input == "character":
            
            print(f"\nCombat Skill: {stats['Combat Skill']}")
            print(f"Health: {stats['current_endurance']}/{stats['max_endurance']}")
            print(f"Selected Skills: {', '.join(stats['Selected Skills'])}")
            continue
        elif player_input == "eat meal":
            consume_meal()
            continue

        elif player_input == "turn on lantern" or player_input == "turn lantern on":
            old_room = current_room  # Store previous room for debugging
            current_room = light_torch(current_room)  # Update room

            if old_room != current_room:  # If the room actually changed
                  
                
                return current_room  # Restart handle_choice() with new room
            else:
                print("")  # No change happened

            continue
        
        elif player_input == "turn off lantern" or player_input == "turn lantern off":
            old_room = current_room
            current_room = turn_off_lantern(current_room)

            if old_room != current_room:
                return current_room
            else:
                print("")
            continue

        elif player_input == "look at watch":
            look_watch()
            continue

        elif player_input == "eat green fruit":
            consume_fruit()
            continue

        elif player_input == "eat red fruit":
            consume_poison_fruit()
            continue

        elif player_input == "look at map" or player_input == "read map":
            look_map()
            continue

                                                                       
        # AI-based interpretation of player input
        ai_result = interpret_player_input(player_input, {"description": room_data["description"], "choices": all_choices, "hidden_text": room_data["hidden_text"], "dropped_items": room_data["dropped_items"]}, current_room)

        if ai_result["type"] == "choice":
            choice = ai_result["value"].strip().lower()
            if choice in valid_choices:
                # Handle room-specific choices
                choice_data = valid_choices[choice]
                if isinstance(choice_data, int):
                    
                    update_alether_effect()
                    return choice_data  # Direct room number
                elif isinstance(choice_data, dict):
                    # Check for skill requirements
                    skill_required = choice_data.get("skill_required")
                    if skill_required and skill_required not in stats["Selected Skills"]:
                        print(f"You cannot take this path. The {skill_required} skill is required.")
                        continue  # Ask for another input

                    dollars_required = choice_data.get("dollars_required", 0)
                    if dollars_required > 0:
                        if inventory["wallet"]["Dollars"] < dollars_required:
                            print(f"You need {dollars_required} dollars to take this path, but you only have {inventory['wallet']['Dollars']} dollars.")
                            continue  # Ask for another input
                        else:
                            # Deduct the required dollars and confirm the choice
                            inventory["wallet"]["Dollars"] -= dollars_required
                            print(f"You spend {dollars_required} dollars.")
                            print(f"Remaining dollars: {inventory['wallet']['Dollars']}")

                    dropped_items_required = choice_data.get("dropped_items_required")
                    destination_if_both = choice_data.get("destination_if_both")
                    destination_if_missing = choice_data.get("destination_if_missing")
                    if dropped_items_required:
                        room_drops = room_data.get("dropped_items", [])
                        has_all_items = all(item in room_drops for item in dropped_items_required)
                        if has_all_items:
                            return destination_if_both
                        else:
                            return destination_if_missing

                    item_required = choice_data.get("item_required")
                    if item_required:
                                # Ensure the item is in the correct inventory slot
                        if item_required not in inventory["backpack"] and item_required not in inventory["chest"] and item_required not in inventory["hands"] and item_required not in inventory["tunic"]:
                            print(f"You cannot take this path. You need the {item_required} to proceed.")
                            continue

                    key_code_required = choice_data.get("key_code_required")
                    if key_code_required:  # If a key code is required
                        entered_code = input("Please input 6-digit key code: ").strip()
                        if entered_code == key_code_required:
                            print("Access Granted. Door Unlocking...")
                            return choice_data["destination"]  # Move to the next room
                        else:
                            print("Access Denied.")
                            return current_room

                    answer_required = choice_data.get("answer_required")
                    if answer_required:
                        print_paragraph("'Very well. But all lab workers must go through a brief job interview. So let me ask you this question. There's a 10 meter high wall. A snail is at the bottom of the wall. It climbs 2 meters in one hour. Then it rests for the next hour, and while resting, it slides down one meter. It continues the same pattern until it reaches the top. How many hours will it take for the snail to reach the top of the wall?'")
                        entered_answer = input("Enter the answer: ").strip()
                        if entered_answer == answer_required:
                            print("Correct!")
                            return choice_data["destination"]
                        else:
                            print("Incorrect.")
                            return choice_data["fail_destination"]
                    
                    weapon_required = choice_data.get("weapon_required")
                    if weapon_required and not any(weapon in inventory["hands"] for weapon in weapon_required):
                        print(f"You cannot take this path. A weapon is required.")
                        continue
                    
                    return choice_data["destination"]
            elif choice in global_choices:
                # Handle global choices using the same logic
                if choice.startswith("drop") or choice.startswith("put down") or choice.startswith("get rid of"):
                    drop_item(current_room, player_input)
                    
                elif choice.startswith("pick up") or choice.startswith("take") or choice.startswith("get") or choice.startswith("put on") or choice.startswith("equip") or choice.startswith("don"):
                    if "take" in choice and "off" in choice:
                        drop_item(current_room, player_input)
                    item_name = player_input[4:].strip()
                    if " all" in choice:
                        get_all(current_room, player_input)
                        continue
                    if item_name:
                        
                        result = pick_up_item(current_room, item_name)
                        
                        if isinstance(result, int):  # If it returned a room number
                            return result
                    else:
                        print("You need to specify an item to pick up.")
                elif choice == "suit up":
                    if "Space Suit" not in inventory["chest"]:
                        pick_up_item(current_room, "space suit")
                    if "Helmet" not in inventory["chest"]:
                        pick_up_item(current_room, "helmet")
                    if "Space Suit" in inventory["chest"] and "Helmet" in inventory["head"]:
                        print("You are suited up.")
                elif choice == "use medical kit":
                    use_medical_kit()
                elif choice == "about":
                    about()
                elif choice == "get all":
                    get_all(current_room, player_input)
                elif choice == "drink alether potion":
                    consume_alether_potion()
                elif choice == "eat laumspur":
                    eat_laumspur()
                elif choice == "use energy cell":
                    use_energy_cell()
                elif choice == "read book":
                    read_book()
                elif choice == "read message":
                    read_message()
                elif choice == "use zosma drone":
                    use_zosma_drone()
                    if current_room == 354:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 356
                    elif current_room in [360, 390, 574, 575]:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 605
                    elif current_room == 400:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 403
                    elif current_room == 421:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 428
                    elif current_room == 442:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 444
                    elif current_room == 447:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 454
                    elif current_room == 488:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 489
                    elif current_room in [492, 493]:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 487
                    elif current_room == 590:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("It flies towards your adversary.")
                            return 607
                    else:
                        if elixer_active and "Zosma Drone" in inventory["tunic"]:
                            print("The drone has no use here.")
                            
                        
                elif choice == "examine vial":
                    examine_vial()
                elif choice == "drink vial":
                    drink_vial()
                elif choice == "drink spirits":
                    drink_spirits()
                elif choice == "open obsidian egg":
                    open_obsidian_egg()
                elif choice == "use obsidian egg":
                    use_obsidian_egg()
                elif choice == "eat replicated meal":
                    eat_replicated_meal()
                elif choice == "examine phaser":
                    examine_phaser()
                elif choice == "set phaser to stun":
                    set_phaser_stun()
                elif choice == "set phaser to medium":
                    set_phaser_medium()
                elif choice == "set phaser to kill":
                    set_phaser_kill()
                elif choice == "use silver egg" or choice == "save game":
                    use_silver_egg(current_room)
                    
                elif choice == "inventory":
                    display_inventory()
                elif choice == "character":
                    print("\nMonk Level 5")
                    print(f"Combat Skill: {stats['Combat Skill']}")
                    print(f"Endurance: {stats['current_endurance']}/{stats['max_endurance']}")
                    print(f"Selected Skills: {', '.join(stats['Selected Skills'])}")
                elif choice == "eat meal":
                    consume_meal()
                elif choice == "turn on lantern" or choice == "turn lantern on":
                    old_room = current_room  # Store previous room for debugging
                    current_room = light_torch(current_room)  # Update room

                    if old_room != current_room:  # If the room actually changed
                          
                        
                        return current_room  # Restart handle_choice() with new room
                    
                        

                    continue
                elif choice == "turn off lantern" or choice == "turn lantern off":
                    old_room = current_room
                    current_room = turn_off_lantern(current_room)

                    if old_room != current_room:
                        return current_room
                    else:
                        print(f"DEBUG: Still in Room {current_room}")
                    continue
                elif choice == "hunt for food":
                    hunt_for_food()
                elif choice == "read scroll":
                    read_scroll()
                elif choice == "look at map" or choice == "read map":
                    look_map()
                elif choice == "look at watch":
                    look_watch()
                elif choice == "eat green fruit":
                    consume_fruit()
                elif choice == "eat red fruit":
                    consume_poison_fruit()
                continue
        elif ai_result["type"] == "generated":
            # AI generated a custom response

            if current_room in ai_response_counters:
                ai_response_counters[current_room] += 1
                
            
            # Check if the condition has been met
            if ai_condition and ai_response_counters[current_room] >= ai_condition["required_responses"]:
                
                return ai_condition["next_room"]

            if current_room in [15, 343]:
                if ai_response_counters[current_room] == 1:
                    print('"You have 20 seconds to comply!"')
                elif ai_response_counters[current_room] == 2:
                    print('"You now have 10 seconds to comply! You are trespassing, and we will be authorized to use lethal force!"')
            else:
                print_paragraph(ai_result["value"])  # Display the response to the player

            
                    
        elif ai_result["type"] == "error":
            print(ai_result["value"])  

def play_game(stats):
    current_room = 1  # Start in room 1
    load_choice = input("Do you want to load a saved game? (yes/no): ").strip().lower()
    if load_choice == "yes":
        loaded_room = load_game()
        if loaded_room is not None:
            current_room = loaded_room
    global ai_response_counters
    global raft_inflated
    global duel_completed
    global mars_visited
    global earth_visited
    global venus_visited
    global energy
    global phaser_setting
    global tarp_attached
    global console_exploded
    skip_description = False
    global torch_active, torch_duration, elixer_active
    global guard_gone
    global garage_door_open
    global infected
    global player_violent
    global prison_visited
    global reversal_start_time
    global reversal_distortion
    global stored_reversal_start_time
    global killed_self
    global know_new_harmony

    while True:

        if current_room == 59:
            if tarp_attached:
                current_room = 86
            elif raft_inflated:
                current_room = 84
        
        if torch_active:
            torch_duration -= 1
            if torch_duration <= 0:
                if "Lantern" in inventory["backpack"]: 
                    torch_active = False
                    print("Your lantern bulb flickers and burns out.")
                    inventory["backpack"].remove("Lantern")

        room_data = rooms[str(current_room)]
        ai_condition = room_data.get("ai_trigger_condition", None)

        apply_infection_penalty()

        if "item_check" in room_data:
            item_check = room_data["item_check"]
            required_item = item_check["item"]
            required_item2 = item_check["item2"]
            success_room = item_check["success"]
            failure_room = item_check["failure"]

            if required_item in inventory["chest"] and required_item2 in inventory["head"]:
                print(f"You have the space suit and helmet.")
                current_room = success_room
            else:
                print(f"You do not have the space suit and helmet.")
                current_room = failure_room

            skip_description = False
            continue

        if "infect_player" in room_data and room_data["infect_player"]:
            if not infected:
                print("You feel a strange sickness coming over you...")
                infected = True

        if "chest_check" in room_data:
            chest_check = room_data["chest_check"]
            required_chest = chest_check["chest"]
            success_room = chest_check["success"]
            failure_room = chest_check["failure"]

            if required_chest in inventory["chest"]:
                current_room = success_room
            else:
                current_room = failure_room

            skip_description = False
            continue

        if "weapon_check" in room_data:
            weapon_check = room_data["weapon_check"]
            required_weapon = weapon_check["weapon"]
            success_room = weapon_check["success"]
            failure_room = weapon_check["failure"]

            if required_weapon in inventory["hands"]:
                print(f"You have the phaser.")
                current_room = success_room
            else:
                current_room = failure_room

            skip_description = False
            continue

        if "lose_specific_item_event" in room_data:
            event = room_data["lose_specific_item_event"]
            item_to_lose = event.get("item")
            custom_message = event.get("message", f"You lose {item_to_lose}.")

            if item_to_lose in inventory["backpack"]:
                inventory["backpack"].remove(item_to_lose)
                print(custom_message)
                print(f"Updated Backpack: {', '.join(inventory['backpack']) if inventory['backpack'] else 'Empty'}")
            else:
                print(f"You do not have {item_to_lose} in your backpack to lose.")

        if "random_loss_event" in room_data:
            event = room_data["random_loss_event"]
            custom_message = event.get("message")
            print(custom_message)
            handle_random_loss_event()

        if "energy_check" in room_data:
            if phaser_setting == 1:
                energy_cost = 3
            elif phaser_setting == 2:
                energy_cost = 6
            elif phaser_setting == 3:
                energy_cost = 10
            energy_condition = room_data["energy_check"]
            threshold = energy_condition.get("threshold", energy_cost)
            success_room = energy_condition.get("success")
            failure_room = energy_condition.get("failure")

            if energy >= threshold:
                print("You fire the phaser.")
                current_room = success_room
                energy -= energy_cost
            else:
                print("Your device sputters. It doesn't have enough energy. Remember to USE ENERGY CELL to reload.")
                current_room = failure_room
            skip_description = False
            continue

        if "wager_event" in room_data:
            new_room = place_wager(current_room)  # Call wager function
            if new_room != current_room:
                current_room = new_room  # If player is moved, update room
                continue

        if "round_count_check" in room_data:
            condition = room_data["round_count_check"]
            threshold = condition.get("threshold", 4)
            success_room = condition.get("success_room")
            failure_room = condition.get("failure_room")

            if round_count >= threshold:
                
                current_room = success_room
                
            else:
                current_room = failure_room
               
            skip_description = False
            continue

        if "roll_dice" in room_data and room_data["roll_dice"].get("enabled", False):
            new_room = roll_dice_game(current_room)
            if new_room != current_room:
                current_room = new_room
                continue

        if "endurance_restore_event" in room_data:
            restore_endurance_if_not_hungry(current_room)

        if "restore_health_event" in room_data:
            restore_health(current_room)
    
        if "skill_check" in room_data:
            skill_check = room_data["skill_check"]
            required_skill = skill_check["skill"]
            success_room = skill_check["success"]
            failure_room = skill_check["failure"]

            if any(skill.startswith(required_skill) for skill in stats["Selected Skills"]):
                print(f"You use your {required_skill} skill successfully!")
                current_room = success_room
            else:
                print(f"You do not have the {required_skill} skill.")
                current_room = failure_room

            skip_description = False
            continue
        
        if torch_active and "torch_lit_redirect" in room_data and "Lantern" in inventory["backpack"]:
            new_room = room_data["torch_lit_redirect"]
            print("Your lantern illuminates a hidden path...")
            current_room = new_room
            continue

        if "torch_off_redirect" in room_data:
            if not torch_active or not "Lantern" in inventory["backpack"]:
                new_room = room_data["torch_off_redirect"]
                print("You are plunged into darkness...")
                current_room = new_room
                continue

        if elixer_active and "elixer_redirect" in room_data:
            new_room = room_data["elixer_redirect"]
            current_room = new_room
            continue
        
        if current_room not in visited:
            visited[current_room] = 1  # First visit
            if "Medicine" in stats["Selected Skills"]:
                room_data = rooms[str(current_room)]
                if "combat" not in room_data and stats["current_endurance"] < stats["max_endurance"]:
                    stats["current_endurance"] += 1
                    print("You are healing.")
                    print(f"Your current health is now {stats['current_endurance']}/{stats['max_endurance']}.")
        else:
            visited[current_room] += 1  # Increment visit count

            
        check_time_reversal(current_room)
        room_data = rooms[str(current_room)]

        if "lose_item_event" in room_data:
            item_type_to_lose = room_data["lose_item_event"]
            lose_item(item_type_to_lose)

        if "sell_item_event" in room_data:
            sell_item(current_room)

        if ai_condition:
            # Initialize the counter for this room if not already set
            if current_room not in ai_response_counters:
                ai_response_counters[current_room] = 0

            # Check if the condition has been met
            if ai_response_counters[current_room] >= ai_condition["required_responses"]:
                print("You feel a shift in the room's energy, and a new path opens.")
                current_room = ai_condition["next_room"]
                continue
        
        # Handle hunger event
        if "hunger_event" in room_data:
            hunger_event = room_data["hunger_event"]
            if isinstance(hunger_event, str):
                print(hunger_event)  # Display custom message
            increase_hunger()

        if "lose_all_items" in room_data and room_data["lose_all_items"]:
            lose_all_items()

        if "track_all_items" in room_data and room_data["track_all_items"]:
            track_all_items()

        if "lose_track_all_items" in room_data and room_data["lose_track_all_items"]:
            lose_track_all_items()

        if "lose_backpack" in room_data and room_data["lose_backpack"]:
            lose_backpack()

        if "lose_weapons" in room_data and room_data["lose_weapons"]:
            lose_weapons()

        if "damage_event" in room_data:
            damage = room_data["damage_event"]
            stats["current_endurance"] -= damage
            stats["current_endurance"] = max(0, stats["current_endurance"])  # Ensure endurance doesn't go below 0
            print(f"You take {damage} points of damage! Current Health: {stats['current_endurance']}.")

            # Check if the player is dead
            if stats["current_endurance"] <= 0:
                print("You have succumbed to your injuries. Game Over.")
                input()  # Wait for the player to press Enter
                display_image("dead.png")
                exit()

        if "restore_endurance_event" in room_data:
            event = room_data["restore_endurance_event"]
            custom_message = event.get("message", "Your endurance is fully restored!")
            once_only = event.get("once_only", False)

            # Restore endurance to maximum
            stats["current_endurance"] = stats["max_endurance"]
            print(custom_message)
            print(f"Your endurance is now {stats['current_endurance']}/{stats['max_endurance']}.")

    # Mark the event as used if it should be one-time
            if once_only:
                room_data.pop("restore_endurance_event", None)

        if "endurance_check" in rooms[str(current_room)]:
            endurance_check = rooms[str(current_room)]["endurance_check"]
            if stats["current_endurance"] >= endurance_check["threshold"]:
                print(f"Your current endurance is {stats['current_endurance']}.")
                current_room = endurance_check["high_endurance_room"]
            else:
                print(f"Your current endurance is {stats['current_endurance']}.")
                current_room = endurance_check["low_endurance_room"]
            continue

        if "cripple_event" in room_data:
            cripple_event = room_data["cripple_event"]
            cripple_amount = cripple_event.get("amount", 0)
            custom_message = cripple_event.get("message", f"You lose {cripple_amount} Combat Skill points.")

            stats["Combat Skill"] -= cripple_amount
            stats["Combat Skill"] = max(0, stats["Combat Skill"])  # Ensure it doesn't go below 0
            print(custom_message)
            print(f"Current Combat Skill: {stats['Combat Skill']}")

        if current_room == 154:
            if killed_self == True:
                current_room = 626
                continue
            elif reversal_distortion != 0:
                current_time = datetime.now() - reversal_distortion
                formatted_time = current_time.strftime("%I:%M %p").lstrip("0")
                if formatted_time == stored_reversal_start_time:
                    current_room = 622
                    continue
        
        if current_room in [180, 182]:
            if know_new_harmony == True:
                current_room = 632
                continue

        if not skip_description:
            # Display room description
            room_data = rooms[str(current_room)]
            if visited[current_room] == 1:
                # First visit description
                
                print_paragraph(room_data["description"])
            else:
                # Subsequent visit description, if available
                if "alt_description" in room_data:
                    
                    print_paragraph(room_data["alt_description"])
                else:
                    # Fallback to default description if no alternate provided
                    print(f"\nRoom {current_room}")
                    print_paragraph(room_data["description"])
        else:
            skip_description = False

        if current_room == 6:
            print_paragraph("\n'The ship's chronometer is reading December 7th, 2045.")
            current_time = datetime.now()
            formatted_time = current_time.strftime("%I:%M %p")
            formatted_time = formatted_time.lstrip("0")
            print(formatted_time)
            print_paragraph("But sir, time is relative, so if we did travel to a different time period, there would be no change in the chronometer.'")

        if current_room in [27, 265, 400, 541, 538, 536, 21, 328, 340, 16, 17, 18, 19, 9, 14]:
            reset_conversation_history()

        if current_room == 182 or current_room == 180:
            reset_conversation_history()

        if current_room == 93:
            reset_conversation_history()

        if current_room == 283:
            use_vial()

        if current_room == 190:
            know_new_harmony = True

        if current_room == 626:
            killed_self = True

        if current_room == 114:
            reset_conversation_history()

        if current_room == 165:
            reset_conversation_history()

        if current_room in [146, 558]:
            give_spirits()

        if current_room == 84:
            inflate_raft()

        if current_room == 23:
            if earth_visited == True:
                current_room = 344
                continue
        
        if current_room == 24:
            earth_visited = True

        if current_room == 358:
            if mars_visited == True:
                current_room = 575
                continue
            else:
                current_room = 574
                continue

        if current_room == 512:
            mars_visited = True

        if current_room == 509:
            if prison_visited == False:
                current_room = 596
                continue
            else:
                current_room = 597
                continue

        if current_room == 599:
            if mars_visited == True:
                current_room = 600
                continue
            else:
                current_room = 601
                continue

        if current_room == 582:
            if mars_visited == True:
                current_room = 583
                continue
            else:
                current_room = 584
                continue

        if current_room == 585:
            if elixer_active == False:
                current_room = 586
                continue
            else:
                current_room = 587
                continue
#Is the dialogue visible here?
        if current_room == 345:
            if mars_visited == True:
                current_room = 33
                continue
            if elixer_active == True:
                current_room = 36
                continue

        if current_room in [279, 280]:
            look_clock()

        if current_room == 86:
            attach_tarp()

        if current_room == 160:
            use_clay()

        if current_room == 348:
            look_map()

        if current_room == 220:
            elixer_active = True

        if current_room == 230:
            if mars_visited == True:
                current_room = 231
                continue
            else:
                current_room = 232
                continue

        if current_room == 232 or current_room == 577 or current_room == 586:
            level_up()

        if current_room in [242, 246]:
            console_exploded = True

        if current_room in [233, 578, 586]:
            stats["Combat Skill"] += 1
            stats["max_endurance"] += 2
            stats["current_endurance"] += 2
            print("Your training has improved your combat skill by 1.")
            print("Your training has improved your health by 2.")

        if current_room == 247:
            give_medical_kit()
        
        if current_room == 29:
            if mars_visited == True:
                current_room = 30
                continue
            elif elixer_active == True:
                current_room = 31
                continue
            else:
                disposition = evaluate_charisma(conversation_history)

# React based on disposition
                if disposition == 2:
                    print_paragraph("'Good news! The emperor actually finds you to be quite charming. Since you have the power to win over the hearts of men and women, what better place to send you than the namesake of love's own goddess, the planet Venus!' He makes a few notes on his clipboard, checks your straps, and then continues. 'We have taken the liberty of refueling your shuttle craft and reprogramming your on board computer so that you can't change course. I'm sure you'll find the accomodations to your liking.' He pats you on the head. 'You are a very special young man. Good luck on your execution.' Kurzon lets out a hideous shrieking laughter and then saunters off.")
                    current_room = 30
                    continue
                else:
                    print_paragraph("'I am sorry, but the emperor has found you to be quite a bore. Since you were so cold towards him, his highness has ordered me to send you to die by frost! We have taken the liberty of refueling your shuttle craft and reprogramming your on board computer so that you can't change course. You are to be sent express delivery to the planet Mars. Ta-ta!' Kurzon lets out a hideous shrieking laughter and then saunters off.")
                    current_room = 31
                    continue
        # Handle random events if any
          # Restart the loop for the new room

        if current_room == 96:
            disposition = evaluate_friendliness(conversation_history)

            if disposition == 2:
                current_room = 97
                continue
            else:
                current_room = 104
                continue

        if current_room == 119:
            disposition = evaluate_charisma(conversation_history)
            if disposition == 2:
                current_room = 120
                continue
            else:
                current_room = 121
                continue

        if current_room == 380:
            prison_visited = True

        if current_room == 561:
            disposition = evaluate_charisma(conversation_history)
            if disposition == 2:
                current_room = 562
                continue
            else:
                current_room = 563
                continue

        if current_room == 409:
            disposition = evaluate_convincingness(conversation_history)
            if disposition == 2:
                current_room = 407
                continue
            else:
                current_room = 403
                continue

        if current_room == 407 or current_room == 416 or current_room == 418:
            guard_gone = True

        if current_room == 21:
            ai_response_counters[343] = 0
            ai_response_counters[15] = 0

        if current_room == 250:
            if console_exploded == True:
                current_room = 243
                continue
            else:
                current_room = 236
                continue

        if current_room == 186:
            disposition = evaluate_friendliness(conversation_history)
            if disposition == 2:
                current_room = 189
                continue
            else:
                current_room = 187
                ai_response_counters[184] = 0
                continue

        if current_room == 272:
            disposition = evaluate_charisma(conversation_history)
            if disposition == 2:
                current_room = 273
                continue
            else:
                current_room = 274
                continue

        if current_room == 543:
            ai_response_counters[542] = 0
            disposition = evaluate_funniness(conversation_history)
            if disposition == 0:
                print("'Jeez, that stunk. Get off the stage before you drive my customers out!'")
                current_room = 534
                continue
            else:
                print("'Alright, you got some laughs kid. Take your reward, but keep your day job.'")
                print(f"You earned {disposition} dollars!")
                inventory["wallet"]["Dollars"] += disposition
                if duel_completed == True:
                    current_room = 534
                    continue
                else:
                    current_room = 544
                    continue

        if current_room == 544:
            duel_completed = True

        if current_room == 608:
            print("\nCongratulations! You have successfully completed your adventure.")
            input("\nPress Enter to exit the game...")
            exit()

        if current_room in [545, 548]:
            player_violent = 2

        if current_room in [550, 557, 555]:
            player_violent = 1

        if current_room == 398:
            if guard_gone == True:
                current_room = 401
                continue
            else:
                current_room = 400
                continue

        if current_room == 559:
            if player_violent == 0:
                print("'Are you a comedian? I love funny guys.' She looks at you in expectation.")
                current_room = 538
                continue
            if player_violent == 1:
                print("When you attempt to address the woman, she gives you the cold shoulder.")
                current_room = 534
                continue
            if player_violent == 2:
                current_room = 560
                continue

        if current_room == 572:
            if prison_visited == False:
                current_room = 573
                continue
            if prison_visited == True:
                if elixer_active == False:
                    current_room = 577
                    continue
                if elixer_active == True:
                    current_room = 581
                    continue

        if current_room == 410:
            if garage_door_open == True:
                current_room = 411
                continue
            else:
                current_room = 412
                continue

        if current_room == 405:
            if garage_door_open == True:
                current_room = 479
                continue
            else:
                current_room = 480
                continue
   
        if current_room == 481:
            garage_door_open = True

        if "combat" in rooms[str(current_room)]:
            combat_data = rooms[str(current_room)]["combat"]
            player_has_surprise_attack = combat_data.get("player_has_surprise_attack", False)
            retreat_section = combat_data.get("retreat_section")
            temp_adjustment = combat_data.get("temp_combat_skill_mod", 0)  # Get the temporary mod, default to 0
            enemy_has_mind_shield = combat_data.get("enemy_has_mind_shield", False)
            enemy_has_mind_blast = combat_data.get("enemy_has_mind_blast", False)
            poisonous=combat_data.get("poisonous", False)
            player_surprised=combat_data.get("player_surprised", False)
            disengage_after = combat_data.get("disengage_after")
            next_section = combat(
                stats,
                combat_data["enemy_name"],
                combat_data["enemy_combat_skill"],
                combat_data["enemy_endurance"],
                current_room,
                retreat_section,
                temp_combat_skill_mod=temp_adjustment,
                enemy_has_mind_shield=enemy_has_mind_shield,
                enemy_has_mind_blast=enemy_has_mind_blast,
                player_has_surprise_attack=player_has_surprise_attack,
                disengage_after=disengage_after,
                poisonous=poisonous,
                player_surprised=player_surprised
            )
            if next_section:
                current_room = next_section  # Move to the retreat section after combat
                continue

        new_room = check_combat_damage_redirect(current_room)
        if new_room != current_room:
            current_room = new_room
            skip_description = False
            continue
        
        new_room = handle_random_event(current_room)
        if new_room != current_room:  # If the room changes due to a random event
            current_room = new_room
            skip_description = True
            # Print the new room number
            print_paragraph(rooms[str(current_room)]["description"])  # Print the new room description
            continue
        
        # Check if the room has any choices
        if "choices" not in rooms[str(current_room)] or not rooms[str(current_room)]["choices"]:
            # No choices available, game ends here
            input()  # Wait for the player to press Enter
            display_image("dead.png")
            exit()

        # Display choices and handle player input
        current_room = handle_choice(current_room)

def main():
    """Main function to run the game."""
    print("Welcome to Space Mission: 2045!")
    open_readme()
    display_image("lonewolf.png")
    stats = character_creation()  # Character creation happens first
    play_game(stats)  # Start the game loop

# Run the game
if __name__ == "__main__":
    main()
 
