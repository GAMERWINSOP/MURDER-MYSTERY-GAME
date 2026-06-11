# 🔍 Murder at Blackwood Manor

A text-based murder mystery game (Clue/Cluedo-style) written in Python. Every playthrough is unique — the victim, murderer, and clue order are randomized.

## Features

- **Randomized victims** — Lord Blackwood, Lady Davenport, or Mr. Sterling is chosen each game
- **3 suspects** — Colonel Mustard, Professor Plum, and Miss Scarlet, each with unique alibis, secrets, and dialogue
- **Crime scene investigation** — visit the scene (study, conservatory, or library) to find physical clues
- **Interrogation system** — question suspects and hear their stories
- **Contradiction mechanic** — compare clues against alibis for bonus points
- **Scoring system** — points for clues found, contradictions spotted, and solving the case
- **Custom content upload** — import your own victims, suspects, clues, and contradictions from a JSON file

## Characters

### Victims

| Name | Description | Weapon | Room |
|------|-------------|--------|------|
| **Lord Blackwood** | A wealthy but cruel estate owner | a bronze candlestick | the study |
| **Lady Davenport** | A mysterious socialite with powerful connections | a jewelled letter opener | the conservatory |
| **Mr. Sterling** | A ruthless businessman with many enemies | a heavy marble bust | the library |

### Suspects

| Name | Occupation |
|------|------------|
| **Colonel Mustard** | Retired military officer |
| **Professor Plum** | Archaeology professor |
| **Miss Scarlet** | Actress and socialite |

## How to Play

```
python Game.py
```

1. **Visit the crime scene** — find clues (limited visits per game)
2. **Interrogate suspects** — question them about their alibis (limited interrogations)
3. **Point out contradictions** — match a clue to a suspect whose alibi it contradicts (+5 pts)
4. **Accuse a suspect** — name the murderer. If correct, you win (+10 pts)
5. **Quit** — abandon the case

## Uploading Custom Content

You can extend the game with your own stories by uploading a JSON file.

### Using the in-game menu

Select option **7. Upload custom content** during the main menu, then enter the path to your JSON file.

### JSON format

Create a file (e.g. `my_case.json`) with this structure:

```json
{
  "victims": [
    {
      "name": "Lord Blackwood",
      "description": "A wealthy but cruel estate owner",
      "weapon": "a bronze candlestick",
      "room": "the study",
      "crime_scene": "A grand mahogany desk sits overturned. Papers are scattered across the floor. Lord Blackwood's body lies near the fireplace, struck from behind. A single candlestick rests on the rug, wiped clean. The window is slightly ajar."
    }
  ],
  "suspects": [
    {
      "name": "Colonel Mustard",
      "occupation": "Retired military officer",
      "alibi": "I was in the library reading war memoirs.",
      "secret": "He owes a fortune to the victim from a gambling debt.",
      "truth": "I was in the library, but I also snuck out to burn an I.O.U.",
      "lie": "I was polishing my medals in the study. Ask the butler."
    },
    {
      "name": "Professor Plum",
      "occupation": "Archaeology professor",
      "alibi": "I was cataloguing artifacts in the drawing room.",
      "secret": "The victim was blackmailing him over a fake artifact he sold.",
      "truth": "I was in the drawing room, terrified the blackmail would go public.",
      "lie": "I was in the conservatory examining a rare vase. Alone."
    },
    {
      "name": "Miss Scarlet",
      "occupation": "Actress and socialite",
      "alibi": "I was rehearsing lines in the ballroom.",
      "secret": "The victim was her secret ex-lover who threatened her career.",
      "truth": "I was in the ballroom, but I saw someone leave the study at 10pm.",
      "lie": "I was on a phone call with my agent the whole time."
    }
  ],
  "clues": [
    "A torn piece of fabric caught on the window latch — dark wool, military grade.",
    "A charred envelope in the fireplace. Only the recipient's name is readable: 'Professor Plum'.",
    "A faint lipstick stain on a glass near the desk — shade 'Crimson Rose', worn only by Miss Scarlet.",
    "Footprints in the garden outside the window. The shoe tread matches army-issue boots.",
    "A crumpled letter in Plum's handwriting: 'I will not be blackmailed any longer.'",
    "A theatre ticket stub from the night of the murder — Miss Scarlet's alibi row was empty."
  ],
  "clue_suspect_links": [0, 1, 2, 0, 1, 2],
  "contradictions": [
    {
      "clue_index": 3,
      "suspect_index": 0,
      "explanation": "Colonel Mustard claims he was in the library all evening, yet army-issue boot prints are found directly outside the study window. If those boots belong to him, he couldn't have been in the library the whole time!"
    },
    {
      "clue_index": 4,
      "suspect_index": 1,
      "explanation": "Professor Plum says he spent the evening calmly cataloguing artifacts, but a crumpled blackmail note in his own handwriting was found at the crime scene. That doesn't sound like someone who was quietly working in another room!"
    },
    {
      "clue_index": 5,
      "suspect_index": 2,
      "explanation": "Miss Scarlet claims she was alone in the ballroom rehearsing lines, yet a ticket stub shows she had a theatre seat reserved for that night — a seat that stayed empty. Why buy a ticket you never use, unless it was meant to create a false trail?"
    }
  ]
}
```

### Rules for custom files

- **Victims**: at least 1 (one is randomly chosen each game)
- **Suspects**: exactly 3 (indexes 0, 1, 2)
- **Clues**: must be an array of strings
- **clue_suspect_links**: same length as clues, each value 0–2 pointing to the linked suspect (0=Mustard, 1=Plum, 2=Scarlet)
- **Contradictions**: optional — each must reference a valid clue_index and suspect_index

If your file is invalid, the game will tell you what's wrong and keep the existing content.

## File Structure

```
Game.py              — Main game script
README.md            — This file
```

## Requirements

- Python 3.6 or higher
- No external dependencies — uses only the standard library


