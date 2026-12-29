# Enigma Machine Simulator

This is a working simulator of the WWII Enigma machine, made with Python and Pygame. I designed it, coded it and drew the artwork myself, and finished it around early 2025.

You can pick your rotors, plug letters together, type on the keyboard and watch the lamps light up, like the real thing.

## Why Enigma?

I was fascinated by Alan Turing's work, first through the film *The Imitation Game* and later through his article about the imitation game. Breaking Enigma was one of the first problems so big that it needed a machine to solve it, and to me that's a big part of where computer science and AI began.

I knew it would be hard to learn how a WWII machine worked and then build it in code, but it was worth it.

I visited Bletchley Park the summer I was coding this. After I finished, I also went to The National Museum of Computing, where I got to see a lot of the machines in real life. I came home with my name punched into paper tape and a piece of the paper the big machines use!

## What it can do

- 5 rotors (I to V) and 3 reflectors (A, B and C) to choose from
- A plugboard to swap pairs of letters
- Rotors that step as you type, including the double step
- A small simulation that shows the path a letter takes through the rotors and back
- A page with all the rotor and reflector wirings, so you can check the results by hand
- An info button on every page that explains how to use it

## How to run it

You need Python 3.

```bash
pip install -r requirements.txt
```

```bash
python main_menu.py
```

1. Press **Traditional**, then the settings icon.
2. Go to **Set Rotors**. Pick a rotor, its starting letter and its notch, and do this three times, from left to right. Then pick a reflector.
3. Close the settings and start typing!

If you don't know the notches, the grey "i" button on the machine screen lists them.

To decrypt a message, set everything back to how it was when you started and type the encrypted version. You should get your original message back.

**Quick test:** rotors I, II, III, all starting at A, notches Q, E, V, reflector B and no plugs. Typing `AAAAA` should give you `BDZGO`.

## The bugs I couldn't find

While I was making this, my results never matched the Enigma simulators online. A lot of them didn't match each other either, and I couldn't see their code, so I thought that was just how it was. That's also why I added the page with the wirings, so anyone using mine can see exactly what it uses.

It turned out that my code had mistakes too. When it was reviewed long after I'd finished, three bugs turned up:

- **Rotor IV's wiring:** some of the numbers in the list were wrong.
- **Rotor stepping:** the middle rotor turned one letter too early, and the left one sometimes kept turning when it shouldn't.
- **Rotor order:** the first rotor you picked was used as the fast one, even though the screen said it was the left one.

They were hard to notice because messages still decrypted perfectly. Encrypting and decrypting had the same mistakes, so they cancelled out. They're all fixed in this version, so it isn't exactly the same as my original.

## The files

| File | What's in it |
|---|---|
| `main_menu.py` | The menu, run this one |
| `enigma_machine.py` | The machine itself |
| `rotors.py`, `rotor_constants.py` | Rotors, reflectors and their wirings |
| `plugboard.py` | The plugboard |
| `enigma_machine_GUI.py` | The machine and settings screens |
| `sample_simulation.py` | The simulation of a letter's path |
| `buttonClass.py`, `shared_constants.py`, `GUI_constants.py` | Buttons, images and everything shared |

## What helped me

I learned how Enigma works from videos, papers and university course material, and followed Pygame tutorials for the menu and buttons. I also used ChatGPT to help me understand modular arithmetic and to compare a few test letters.

## Art and font

Artwork drawn by me in Procreate, using a photo of an Enigma machine as reference. The small info, settings and close icons and the light grey key circles are the only exceptions. I like the hand-drawn, lo-fi look they give it.

The font is [VT323](https://github.com/google/fonts/tree/main/ofl/vt323) by The VT323 Project Authors, under the SIL Open Font License 1.1 (see `assets/fonts/VT323-LICENSE.txt`).
