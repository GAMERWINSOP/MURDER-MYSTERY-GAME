# -*- coding: utf-8 -*-
import json
import os
import random

# ─── Victims ──────────────────────────────────────────────────────────────────
# Each game picks a DIFFERENT victim at random — makes every playthrough unique!

VICTIMS = [
    {
        "name": "Lord Blackwood",
        "description": "A wealthy but cruel estate owner",
        "weapon": "a bronze candlestick",
        "room": "the study",
        "crime_scene": (
            "A grand mahogany desk sits overturned. Papers are scattered across "
            "the floor. Lord Blackwood's body lies near the fireplace, struck "
            "from behind. A single candlestick rests on the rug, wiped clean. "
            "The window is slightly ajar."
        ),
    },
    {
        "name": "Lady Davenport",
        "description": "A mysterious socialite with powerful connections",
        "weapon": "a jewelled letter opener",
        "room": "the conservatory",
        "crime_scene": (
            "Potted plants lie knocked over. Lady Davenport's body is slumped "
            "over a marble table, a jewelled letter opener buried in her back. "
            "A single silk glove rests nearby. The French doors leading to the "
            "garden are wide open."
        ),
    },
    {
        "name": "Mr. Sterling",
        "description": "A ruthless businessman with many enemies",
        "weapon": "a heavy marble bust",
        "room": "the library",
        "crime_scene": (
            "Bookshelves have been ransacked. Mr. Sterling's body lies at "
            "the foot of a ladder, a marble bust of Shakespeare shattered "
            "beside him. A wall safe hangs open, completely empty."
        ),
    },
]

# ─── Suspects ────────────────────────────────────────────────────────────────
# Each suspect is a dictionary inside a list.

SUSPECTS = [
    {
        "name": "Colonel Mustard",
        "occupation": "Retired military officer",
        "alibi": "I was in the library reading war memoirs.",
        "secret": "He owes a fortune to the victim from a gambling debt.",
        "truth": "I was in the library, but I also snuck out to burn an I.O.U.",
        "lie": "I was polishing my medals in the study. Ask the butler.",
    },
    {
        "name": "Professor Plum",
        "occupation": "Archaeology professor",
        "alibi": "I was cataloguing artifacts in the drawing room.",
        "secret": "The victim was blackmailing him over a fake artifact he sold.",
        "truth": "I was in the drawing room, terrified the blackmail would go public.",
        "lie": "I was in the conservatory examining a rare vase. Alone.",
    },
    {
        "name": "Miss Scarlet",
        "occupation": "Actress and socialite",
        "alibi": "I was rehearsing lines in the ballroom.",
        "secret": "The victim was her secret ex-lover who threatened her career.",
        "truth": "I was in the ballroom, but I saw someone leave the study at 10pm.",
        "lie": "I was on a phone call with my agent the whole time.",
    },
]

INTERROGATIONS_MAX = 3
CLUES_VISIT_MAX = 2  # how many times the player can visit the crime scene

# ─── Clues (stored in a list) ────────────────────────────────────────────────

CLUES = [
    "A torn piece of fabric caught on the window latch \u2014 dark wool, military grade.",
    "A charred envelope in the fireplace. Only the recipient's name is readable: 'Professor Plum'.",
    "A faint lipstick stain on a glass near the desk \u2014 shade 'Crimson Rose', worn only by Miss Scarlet.",
    "Footprints in the garden outside the window. The shoe tread matches army-issue boots.",
    "A crumpled letter in Plum's handwriting: 'I will not be blackmailed any longer.'",
    "A theatre ticket stub from the night of the murder \u2014 Miss Scarlet's alibi row was empty.",
]

# Each clue is linked to a suspect index (0 = Mustard, 1 = Plum, 2 = Scarlet)
# This helps beginners see how clues connect to suspects
CLUE_SUSPECT_LINKS = [
    0,   # military fabric -> Colonel Mustard
    1,   # charred envelope -> Professor Plum
    2,   # lipstick stain -> Miss Scarlet
    0,   # army boots -> Colonel Mustard
    1,   # blackmail letter -> Professor Plum
    2,   # theatre stub -> Miss Scarlet
]

# ─── Contradictions ──────────────────────────────────────────────────────────
# A contradiction is when a CLUE conflicts with what a SUSPECT claimed in their alibi.
# Finding one earns the detective bonus points!

CONTRADICTIONS = [
    {
        "clue_index": 3,   # "Footprints in the garden... army-issue boots"
        "suspect_index": 0,  # Colonel Mustard
        "explanation": (
            "Colonel Mustard claims he was in the library all evening, yet "
            "army-issue boot prints are found directly outside the study "
            "window. If those boots belong to him, he couldn't have been in "
            "the library the whole time!"
        ),
    },
    {
        "clue_index": 4,   # "Crumpled letter in Plum's handwriting"
        "suspect_index": 1,  # Professor Plum
        "explanation": (
            "Professor Plum says he spent the evening calmly cataloguing "
            "artifacts, but a crumpled blackmail note in his own handwriting "
            "was found at the crime scene. That doesn't sound like someone "
            "who was quietly working in another room!"
        ),
    },
    {
        "clue_index": 5,   # "Theatre ticket stub — Miss Scarlet's row empty"
        "suspect_index": 2,  # Miss Scarlet
        "explanation": (
            "Miss Scarlet claims she was alone in the ballroom rehearsing "
            "lines, yet a ticket stub shows she had a theatre seat reserved "
            "for that night — a seat that stayed empty. Why buy a ticket "
            "you never use, unless it was meant to create a false trail?"
        ),
    },
]


# ─── Helper functions ────────────────────────────────────────────────────────

def pick_victim(victims):
    """Randomly pick one victim for this game."""
    return random.choice(victims)


def pick_murderer(suspects):
    """Randomly pick one suspect as the murderer."""
    murderer = random.choice(suspects)
    murderer["is_murderer"] = True
    return murderer


def print_intro(victim):
    """Print the game introduction with the current victim."""
    print("=" * 58)
    print("            \U0001f50d  MURDER AT BLACKWOOD MANOR  \U0001f50d")
    print("=" * 58)
    print()
    print(victim["name"] + " has been found dead in " + victim["room"])
    print("struck with " + victim["weapon"] + ".")
    print("  (" + victim["description"] + ")")
    print()
    print("You have " + str(INTERROGATIONS_MAX) + " interrogations")
    print("and " + str(CLUES_VISIT_MAX) + " crime scene visits to solve the case.")
    print()


def show_suspects(suspects):
    """Display numbered list of suspects."""
    print()
    print("--- SUSPECTS ---")
    for i, s in enumerate(suspects, 1):
        print("  " + str(i) + ". " + s["name"] + " \u2014 " + s["occupation"])
    print()


def visit_crime_scene(clues_found, collected_clues, victim):
    """Visit the crime scene and discover a new clue."""
    # Pick a clue we haven't found yet
    available = []
    for i in range(len(CLUES)):
        if i not in clues_found:
            available.append(i)

    if not available:
        print()
        print("  You've already found all the clues. Nothing new here.")
        print()
        return clues_found, collected_clues

    chosen_index = random.choice(available)
    clue_text = CLUES[chosen_index]
    suspect_index = CLUE_SUSPECT_LINKS[chosen_index]
    suspect_name = SUSPECTS[suspect_index]["name"]

    clues_found.append(chosen_index)
    collected_clues.append(clue_text)

    print()
    print("--- CRIME SCENE: " + victim["room"].upper() + " ---")
    print("  " + victim["crime_scene"])
    print()
    print("  You search the room carefully and find something...")
    print()
    print("  [CLUE FOUND] " + clue_text)
    print("  (This might point to " + suspect_name + "...)")
    print()

    return clues_found, collected_clues


def show_clues(collected_clues):
    """Display all clues the player has collected so far."""
    print()
    print("--- YOUR CLUES ---")
    if not collected_clues:
        print("  You haven't found any clues yet.")
        print("  Try visiting the crime scene first!")
    else:
        for i, clue in enumerate(collected_clues, 1):
            print("  " + str(i) + ". " + clue)
    print()


def interrogate(suspect):
    """Interrogate a suspect and print their response."""
    print()
    print("You question " + suspect["name"] + "...")
    print('  "' + suspect["alibi"] + '"')
    print()

    if suspect.get("is_murderer"):
        print(suspect["name"] + " shifts nervously and says:")
        print('  "' + suspect["lie"] + '"')
        print("  \U0001f440 They seem to be hiding something...")
    else:
        print(suspect["name"] + " takes a breath and confides:")
        print('  "' + suspect["truth"] + '"')
        print("  (They also mention: " + suspect["secret"] + ")")
    print()


def accuse(suspect):
    """Return True if the accused is the murderer."""
    if suspect.get("is_murderer"):
        print()
        print("=" * 58)
        print("  \U0001f3c6  YOU WIN! " + suspect["name"] + " confesses to the murder!")
        print("  The motive was: " + suspect["secret"])
        print("=" * 58)
        print()
        return True
    else:
        print()
        print("\u274c  " + suspect["name"] + " is INNOCENT!")
        print("  The real murderer is still at large. Game over!")
        print()
        return False


def show_score(score):
    """Display the current detective score."""
    print()
    print("  \U0001f3af  Detective Score: " + str(score) + " points")
    print()


def choose_suspect(suspects):
    """Prompt the player to pick a suspect by number. Returns the suspect dict."""
    while True:
        try:
            choice = input("  Enter the number of your suspect: ")
            index = int(choice) - 1
            if 0 <= index < len(suspects):
                return suspects[index]
            else:
                print("  Please enter a number between 1 and " + str(len(suspects)) + ".")
        except ValueError:
            print("  Invalid input. Please enter a number.")


def choose_clue(collected_clues):
    """Prompt the player to pick a clue by number. Returns the clue index and text."""
    if not collected_clues:
        print()
        print("  You haven't found any clues yet. Visit the crime scene first!")
        print()
        return None, None

    print()
    print("--- YOUR CLUES ---")
    for i, clue in enumerate(collected_clues, 1):
        print("  " + str(i) + ". " + clue)
    print()

    while True:
        try:
            choice = input("  Enter the number of the clue: ")
            index = int(choice) - 1
            if 0 <= index < len(collected_clues):
                # We need the original CLUES index, so look it up
                clue_text = collected_clues[index]
                for i, text in enumerate(CLUES):
                    if text == clue_text:
                        return i, clue_text
                return index, clue_text  # fallback
            else:
                print("  Please enter a number between 1 and " + str(len(collected_clues)) + ".")
        except ValueError:
            print("  Invalid input. Please enter a number.")


def find_contradiction(clues_found, suspect, collected_clues, contradictions_found):
    """Check if there is a contradiction between a clue and the suspect's alibi."""
    suspect_index = -1
    for i, s in enumerate(SUSPECTS):
        if s["name"] == suspect["name"]:
            suspect_index = i
            break

    # Find any contradiction involving this suspect that we have the clue for
    for c in CONTRADICTIONS:
        if c["suspect_index"] != suspect_index:
            continue
        if c["clue_index"] not in clues_found:
            continue
        # Already found?
        already_found = False
        for found in contradictions_found:
            if found["suspect_index"] == c["suspect_index"] and found["clue_index"] == c["clue_index"]:
                already_found = True
                break
        if already_found:
            continue

        return c

    return None


def point_out_contradiction(suspects, clues_found, collected_clues, contradictions_found, detective_score):
    """Let the player try to point out a contradiction between a clue and a suspect's alibi."""
    print()
    print("--- POINT OUT A CONTRADICTION ---")
    print("  Pick a suspect and a clue that doesn't match their alibi.")
    print()

    show_suspects(suspects)
    suspect = choose_suspect(suspects)

    clue_index, clue_text = choose_clue(collected_clues)
    if clue_index is None:
        return detective_score, contradictions_found

    # Check if there's a real contradiction
    contradiction = find_contradiction(clues_found, suspect, collected_clues, contradictions_found)

    if contradiction is None:
        print()
        print("  Hmm, that clue doesn't seem to contradict what " + suspect["name"] + " said.")
        print("  Keep investigating and try another combination!")
        print()
        return detective_score, contradictions_found

    # If the clue matches, but it's not THE contradiction for this suspect
    if contradiction["clue_index"] != clue_index:
        print()
        print("  Interesting observation, but that clue doesn't directly contradict the alibi.")
        print("  Try comparing a different clue with what " + suspect["name"] + " claimed!")
        print()
        return detective_score, contradictions_found

    # SUCCESS! The player found a real contradiction
    contradictions_found.append(contradiction)
    detective_score += 5

    print()
    print("  \U0001f4a1  BRILLIANT DEDUCTION! You found a contradiction!")
    print()
    print("  " + suspect["name"] + " said: \"" + suspect["alibi"] + "\"")
    print()
    print("  But the clue says:")
    print("  \"" + clue_text + "\"")
    print()
    print("  " + contradiction["explanation"])
    print()
    print("  \U0001f3af  +5 detective points!")
    print()

    return detective_score, contradictions_found


# ─── Upload custom content ───────────────────────────────────────────────────

def upload_custom_content():
    """Load custom victims, suspects, clues, and contradictions from a JSON file."""
    print()
    print("--- UPLOAD CUSTOM CONTENT ---")
    print("  Enter the path to a JSON file with your own case.")
    print()

    path = input("  File path: ").strip().strip('"').strip("'")

    if not path:
        print()
        print("  \u274c  No file specified. Keeping current content.")
        print()
        return

    if not os.path.isfile(path):
        print()
        print("  \u274c  File not found: " + path)
        print()
        return

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print()
        print("  \u274c  Could not read file: " + str(e))
        print()
        return

    # Validate
    errors = []

    if "victims" not in data or not isinstance(data["victims"], list) or len(data["victims"]) < 1:
        errors.append("'victims' must be a list with at least 1 entry")

    if "suspects" not in data or not isinstance(data["suspects"], list) or len(data["suspects"]) != 3:
        errors.append("'suspects' must be a list with exactly 3 entries")

    if "clues" not in data or not isinstance(data["clues"], list) or len(data["clues"]) < 1:
        errors.append("'clues' must be a non-empty list of strings")

    if "clue_suspect_links" not in data or not isinstance(data["clue_suspect_links"], list):
        errors.append("'clue_suspect_links' must be a list")
    elif len(data["clues"]) != len(data["clue_suspect_links"]):
        errors.append("'clue_suspect_links' length must match 'clues' length")

    # Validate each victim has required fields
    if "victims" in data and isinstance(data["victims"], list):
        for i, v in enumerate(data["victims"]):
            for field in ("name", "description", "weapon", "room", "crime_scene"):
                if field not in v:
                    errors.append("victim[" + str(i) + "] missing field: " + field)
                    break

    # Validate each suspect has required fields
    if "suspects" in data and isinstance(data["suspects"], list):
        for i, s in enumerate(data["suspects"]):
            for field in ("name", "occupation", "alibi", "secret", "truth", "lie"):
                if field not in s:
                    errors.append("suspect[" + str(i) + "] missing field: " + field)
                    break

    # Validate contradictions if present
    if "contradictions" in data:
        if not isinstance(data["contradictions"], list):
            errors.append("'contradictions' must be a list")
        else:
            for i, c in enumerate(data["contradictions"]):
                if "clue_index" not in c:
                    errors.append("contradiction[" + str(i) + "] missing 'clue_index'")
                if "suspect_index" not in c:
                    errors.append("contradiction[" + str(i) + "] missing 'suspect_index'")
                if "explanation" not in c:
                    errors.append("contradiction[" + str(i) + "] missing 'explanation'")

    if errors:
        print()
        print("  \u274c  Validation failed! The file has the following problems:")
        print()
        for err in errors:
            print("    - " + err)
        print()
        print("  Keeping the current game content unchanged.")
        print()
        return

    # Apply the custom content
    global VICTIMS, SUSPECTS, CLUES, CLUE_SUSPECT_LINKS, CONTRADICTIONS

    VICTIMS[:] = data["victims"]
    SUSPECTS[:] = data["suspects"]
    CLUES[:] = data["clues"]
    CLUE_SUSPECT_LINKS[:] = data["clue_suspect_links"]

    if "contradictions" in data:
        CONTRADICTIONS[:] = data["contradictions"]
    else:
        CONTRADICTIONS[:] = []

    print()
    print("  \u2705  Custom content loaded successfully!")
    print("  Victims (" + str(len(VICTIMS)) + "), Suspects (" + str(len(SUSPECTS)) + "),")
    print("  Clues (" + str(len(CLUES)) + "), Contradictions (" + str(len(CONTRADICTIONS)) + ")")
    print()


# ─── Main game loop ──────────────────────────────────────────────────────────

def play_game():
    """Run one full game of Murder Mystery."""
    # Pick a random victim for this game
    victim = pick_victim(VICTIMS)

    # Reset suspects - make a fresh copy each game
    suspects = []
    for s in SUSPECTS:
        copy = dict(s)
        copy["is_murderer"] = False
        suspects.append(copy)

    murderer = pick_murderer(suspects)
    interrogations_left = INTERROGATIONS_MAX
    visits_left = CLUES_VISIT_MAX
    clues_found = []       # indices into CLUES
    collected_clues = []   # the actual clue text
    contradictions_found = []  # contradictions the player has spotted
    detective_score = 0
    game_over = False

    print_intro(victim)

    while not game_over:
        print("-- Actions remaining: " + str(interrogations_left) +
              " interrogations, " + str(visits_left) + " scene visits --")
        show_score(detective_score)
        print("  [1] Visit crime scene (find clues)")
        print("  [2] View your clues")
        print("  [3] Interrogate a suspect")
        print("  [4] \U0001f4a1 Point out a contradiction")
        print("  [5] Accuse a suspect")
        print("  [6] Quit")
        print("  [7] Upload custom content")
        choice = input("  What do you do? ").strip()

        if choice == "1":
            if visits_left <= 0:
                print()
                print("  \u26a0\ufe0f  No crime scene visits left! Use your clues and interrogations.")
                print()
                continue
            clues_found, collected_clues = visit_crime_scene(clues_found, collected_clues, victim)
            visits_left -= 1
            detective_score += 2  # +2 points for finding a clue
            print("  \U0001f3af  +2 detective points for finding a clue!")
            print()

        elif choice == "2":
            show_clues(collected_clues)

        elif choice == "3":
            if interrogations_left <= 0:
                print()
                print("  \u26a0\ufe0f  No interrogations left! You must accuse someone.")
                print()
                continue
            show_suspects(suspects)
            suspect = choose_suspect(suspects)
            interrogate(suspect)
            interrogations_left -= 1

        elif choice == "4":
            detective_score, contradictions_found = point_out_contradiction(
                suspects, clues_found, collected_clues,
                contradictions_found, detective_score
            )

        elif choice == "5":
            show_suspects(suspects)
            suspect = choose_suspect(suspects)
            if accuse(suspect):
                detective_score += 10  # bonus for catching the right person
                print("  \U0001f3af  +10 detective points for solving the case!")
                print()
                game_over = True
            else:
                game_over = True

        elif choice == "6":
            print()
            print("  The case goes cold. You fled Blackwood Manor in disgrace.")
            print()
            game_over = True

        elif choice == "7":
            upload_custom_content()

        else:
            print("  Invalid option. Choose 1, 2, 3, 4, 5, 6, or 7.")

    # ─── End of game score summary ───────────────────────────────────────
    print()
    print("=" * 58)
    print("            \U0001f3af  CASE CLOSED: SCORE SUMMARY  \U0001f3af")
    print("=" * 58)
    print()
    print("  Victim this game: " + victim["name"])
    print("  Murder weapon:    " + victim["weapon"])
    print("  Crime scene:      " + victim["room"])
    print("  Murderer:         " + murderer["name"])
    print()
    print("  Clues found:      " + str(len(collected_clues)) + " (+" + str(len(collected_clues) * 2) + " pts)")
    print("  Contradictions:   " + str(len(contradictions_found)) + " (+" + str(len(contradictions_found) * 5) + " pts)")
    if detective_score >= 10:
        print("  Solved correctly:  +10 pts")
    print("  \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500")
    print("  TOTAL SCORE:      " + str(detective_score) + " points")
    print()

    if detective_score >= 10:
        print("  \U0001f31f  Outstanding detective work!")
    elif detective_score >= 5:
        print("  \U0001f44d  Not bad, detective. Room for improvement.")
    else:
        print("  \U0001f914  Keep practicing. Every detective starts somewhere.")
    print()

    # Play again?
    again = input("  Play again? (y/n): ").strip().lower()
    if again == "y" or again == "yes":
        print()
        print("=" * 58)
        play_game()
    else:
        print()
        print("  Thanks for playing! \U0001f575\ufe0f")
        print()


# ─── Entry point ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    play_game()
