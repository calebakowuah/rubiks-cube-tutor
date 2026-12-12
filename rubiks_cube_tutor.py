#!/usr/bin/env python3
"""Rubik's Cube Tutor: interactive 3x3 lessons, drills, quizzes and progress."""
import json
import random
import re
from pathlib import Path

PROGRESS_FILE = Path.home() / '.rubiks_cube_tutor_progress.json'

LESSONS = [
    ('Beginner', 'Cube anatomy and notation', '''Centers define each face's color. Edges have two stickers; corners have three.
Hold the cube consistently: U=up, D=down, L=left, R=right, F=front, B=back.
A letter means a clockwise quarter turn WHEN LOOKING DIRECTLY AT THAT FACE.
An apostrophe means counterclockwise; 2 means a half turn.
Example: R U R' U' is called the sexy move.''', 'R U R\' U\''),
    ('Beginner', 'White cross', '''Choose white as your first face. Make a white cross with four white edges.
IMPORTANT: each edge's side color must also match its side center.
One easy method: make a white daisy around the yellow center, align each petal's
other color with its center, then turn that face 180 degrees to send it to white.
Check all four side colors before continuing.''', 'F2 R2 B2 L2'),
    ('Beginner', 'White corners', '''Hold white on the bottom. Find a white corner in the top layer and put it above
its correct slot, between its two matching side centers. With the slot at front-right,
repeat R U R' U' until the corner inserts correctly. Reposition as needed.
If a corner is stuck incorrectly in the bottom, use the trigger to bring it out.''', 'R U R\' U\''),
    ('Beginner', 'Middle-layer edges', '''Keep white on bottom. Find a top-layer edge with NO yellow sticker.
Turn U until its front-facing color matches the front center.
To insert to the RIGHT: U R U' R' U' F' U F.
To insert to the LEFT: U' L' U L U F U' F'.
If an edge is incorrectly inserted, use one of these to eject it first.''', 'U R U\' R\' U\' F\' U F'),
    ('Beginner', 'Yellow cross', '''Keep yellow on top. Ignore yellow corners for now.
Use F R U R' U' F' to orient the top edges.
For a line, hold it horizontally. For an L, hold yellow edges at back and left.
For a dot, apply the algorithm and reassess. Repeat until a yellow cross appears.''', 'F R U R\' U\' F\''),
    ('Beginner', 'Position yellow edges', '''Rotate U to match as many yellow-cross edge side colors as possible.
Use R U R' U R U2 R' to cycle top-layer edges; adjust U and repeat as needed.
After each application, check all four edge colors against their side centers.
This step positions edges; it does not necessarily finish the yellow face.''', 'R U R\' U R U2 R\''),
    ('Beginner', 'Position yellow corners', '''A corner is positioned correctly when its three colors match the three
surrounding centers, even if yellow is not facing up.
If one corner is positioned correctly, hold it at upper-front-right.
Apply U R U' L' U R' U' L; reassess and repeat until all four corners
are in their correct locations. If none is correct, apply once then reassess.''', 'U R U\' L\' U R\' U\' L'),
    ('Beginner', 'Orient yellow corners', '''Keep yellow on top and keep the same front face throughout this step.
Place an incorrectly oriented corner at upper-front-right. Repeat R' D' R D
until its yellow sticker faces up (usually 2 or 4 repetitions).
Turn ONLY U to bring the next incorrect corner to upper-front-right.
The cube may look scrambled midway: do not rotate the whole cube or panic.
Finish each R' D' R D repetition completely, then align U at the end.''', 'R\' D\' R D'),
    ('Intermediate', 'Intuitive F2L', '''Instead of solving white corners and middle edges separately, pair each
matching corner and edge in the top layer and insert them together.
Practice spotting a pair, separating pieces, pairing them, then inserting
without disturbing solved slots. Start with the front-right slot.
A useful trigger is R U R' U'; F2L is not one universal algorithm.''', 'R U R\' U\''),
    ('Intermediate', 'Finger tricks and lookahead', '''Practice R U R' U' slowly and smoothly with minimal regrips.
Look for the NEXT pair while inserting the current one.
Turn slowly enough to track pieces instead of stopping between moves.
Use timed drills, but prioritize accuracy and consistent recognition.''', 'R U R\' U\''),
    ('Intermediate', 'Two-look OLL', '''OLL = Orient Last Layer. Two-look OLL first orients yellow edges,
then orients yellow corners. One edge-orientation case uses F R U R' U' F'.
A common corner-orientation algorithm (Sune) is R U R' U R U2 R'.
These algorithms apply to particular patterns, NOT every OLL case.
Learn case recognition before applying an algorithm.''', 'R U R\' U R U2 R\''),
    ('Intermediate', 'Two-look PLL', '''PLL = Permute Last Layer, after all yellow stickers face up.
Two-look PLL positions corners, then edges. A common edge cycle (Ua perm) is:
R U' R U R U R U' R' U' R2.
This is a specific case, not a universal PLL solution.
Learn to recognize cases and align the final U face (AUF).''', 'R U\' R U R U R U\' R\' U\' R2'),
    ('Advanced', 'Full CFOP roadmap', '''CFOP: Cross -> F2L -> OLL -> PLL.
Plan the cross during inspection, aim for efficient F2L pairs, learn 57 OLL
and 21 PLL cases with recognition from multiple angles.
Memorize algorithms by movement patterns, not only letter strings.
Build a case notebook and learn a few cases per day.''', 'R U R\' U R U2 R\''),
    ('Advanced', 'Cross planning and inspection', '''Use inspection to plan the entire cross before starting.
Track cross-edge locations and orientations. Seek low-move solutions, but
avoid sacrificing flow for a theoretical move minimum.
Advanced goal: plan the first F2L pair while executing the cross.''', 'F R U R\' U\' F\''),
    ('Advanced', 'Advanced F2L and turning', '''Learn rotations-free insertions, back-slot solutions, and how to preserve
other pairs. Practice lookahead with deliberately slow turning.
Measure cross, F2L, OLL and PLL splits separately to identify bottlenecks.
Use efficient finger tricks and avoid unnecessary cube rotations.''', 'R U R\' U\''),
]

QUIZ = [
    ('What does R\' mean?', ['Right face clockwise', 'Right face counterclockwise', 'Rotate whole cube'], 1),
    ('What does U2 mean?', ['Up face 180 degrees', 'Up face 90 degrees', 'Undo two moves'], 0),
    ('How many edge pieces does a 3x3 cube have?', ['8', '12', '6'], 1),
    ('What must match when the white cross is finished?', ['Only white stickers', 'Edge side colors and centers', 'All corners'], 1),
    ('What is F2L?', ['First Two Layers', 'Final Two Layers', 'Fast Two Looks'], 0),
    ('What does OLL do?', ['Permutes last layer', 'Orients last layer', 'Solves cross'], 1),
    ('What does PLL do?', ['Permutes last layer', 'Orients first layer', 'Scrambles edges'], 0),
    ('How many standard full OLL cases are there?', ['21', '57', '12'], 1),
    ('How many standard PLL cases are there?', ['57', '12', '21'], 2),
]

MOVES = re.compile(r"^(?:[URFDLB](?:2|')?)(?:\s+[URFDLB](?:2|')?)*$")
FACES = 'URFDLB'


def get_progress():
    try:
        data = json.loads(PROGRESS_FILE.read_text(encoding='utf-8'))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_progress(progress):
    try:
        PROGRESS_FILE.write_text(json.dumps(progress, indent=2), encoding='utf-8')
    except OSError as exc:
        print(f'Could not save progress: {exc}')


def pause():
    input('\nPress Enter to return to the menu...')


def choose_level():
    print('\n1. Beginner   2. Intermediate   3. Advanced   4. All lessons')
    return {'1': 'Beginner', '2': 'Intermediate', '3': 'Advanced', '4': None}.get(input('Choose: ').strip(), 'Beginner')


def show_lessons(progress):
    level = choose_level()
    selected = [(i, x) for i, x in enumerate(LESSONS) if level is None or x[0] == level]
    print('\nLESSONS')
    for n, (i, (lv, title, _, _)) in enumerate(selected, 1):
        check = '✓' if str(i) in progress.get('completed', []) else ' '
        print(f'{n:2}. [{check}] {lv}: {title}')
    value = input('\nLesson number (Enter to cancel): ').strip()
    if not value.isdigit() or not 1 <= int(value) <= len(selected):
        return
    i, (lv, title, body, algorithm) = selected[int(value) - 1]
    print(f'\n=== {lv.upper()}: {title} ===\n\n{body}')
    print(f'\nPractice algorithm: {algorithm}')
    print('Notation: clockwise is viewed directly at the named face.')
    if input('\nMark lesson complete? (y/n): ').strip().lower() == 'y':
        completed = progress.setdefault('completed', [])
        if str(i) not in completed:
            completed.append(str(i))
        save_progress(progress)
        print('Saved!')


def scramble():
    # Avoid consecutive moves on the same face or same axis.
    axis = {'U': 0, 'D': 0, 'L': 1, 'R': 1, 'F': 2, 'B': 2}
    last = None
    moves = []
    for _ in range(20):
        choices = [f for f in FACES if last is None or axis[f] != axis[last]]
        face = random.choice(choices)
        moves.append(face + random.choice(['', "'", '2']))
        last = face
    print('\n20-move practice scramble (hold the same cube orientation):')
    print(' '.join(moves))
    print('\nApply to a SOLVED cube. This is a scramble, not a solution.')
    pause()


def drills():
    level = choose_level()
    choices = [(title, alg) for lv, title, _, alg in LESSONS if level is None or lv == level]
    title, algorithm = random.choice(choices)
    print(f'\nDrill: {title}\nMoves: {algorithm}')
    print('Repeat the sequence 5 times slowly, then 5 times smoothly.')
    print('Focus on accurate notation and minimal regrips.')
    pause()


def quiz(progress):
    questions = random.sample(QUIZ, min(5, len(QUIZ)))
    score = 0
    for question, options, answer in questions:
        print('\n' + question)
        for i, option in enumerate(options, 1):
            print(f'  {i}. {option}')
        response = input('Answer (1-3): ').strip()
        if response == str(answer + 1):
            print('Correct!')
            score += 1
        else:
            print(f'Correct answer: {options[answer]}')
    print(f'\nScore: {score}/{len(questions)}')
    progress['best_quiz'] = max(score, progress.get('best_quiz', 0))
    save_progress(progress)
    pause()


def notation():
    print('''\nMOVE NOTATION CHEAT SHEET
R right | L left | U up | D down | F front | B back
R  = clockwise right face, viewed from the right
R' = counterclockwise right face, viewed from the right
R2 = right face half-turn
U2 = up face half-turn
Moves are read left to right. Keep cube orientation fixed unless instructed.
Example: R U R' U' = right, up, right inverse, up inverse.''')
    pause()


def algorithm_checker():
    s = input('\nEnter an algorithm using U D L R F B, apostrophe and 2: ').strip().upper()
    if not s or not MOVES.fullmatch(s):
        print('Invalid notation. Example: R U R\' U\'')
    else:
        moves = s.split()
        print(f'Valid notation: {len(moves)} face turns (half turns count as one token).')
        print('Practice each turn slowly, then gradually increase speed.')
    pause()


def main():
    progress = get_progress()
    while True:
        completed = len(progress.get('completed', []))
        print(f'''\n{'=' * 45}
       RUBIK'S CUBE TUTOR (3x3)
{'=' * 45}
Completed: {completed}/{len(LESSONS)} lessons | Best quiz: {progress.get('best_quiz', 0)}/5
1. Guided lessons
2. Move notation reference
3. Generate a practice scramble
4. Algorithm practice drill
5. Take a quiz
6. Check algorithm notation
7. Exit''')
        choice = input('Select (1-7): ').strip()
        if choice == '1': show_lessons(progress)
        elif choice == '2': notation()
        elif choice == '3': scramble()
        elif choice == '4': drills()
        elif choice == '5': quiz(progress)
        elif choice == '6': algorithm_checker()
        elif choice == '7':
            print('Happy cubing!')
            break
        else: print('Choose a number from 1 to 7.')


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nGoodbye!')
