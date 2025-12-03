import random

# trying to load jokes file (setup?Punchline)
jokes = []
try:
    f = open("randomJokes.txt","r",encoding="utf8")
    for j in f:
        if "?" in j:
            jokes.append(j.strip())
    f.close()
except:
    print("file missing i guess???")
    jokes = ["Why??idk"]

def getJoke():
    # pick random
    j = random.choice(jokes)
    if "?" in j:
        stuff = j.split("?")
        setup = stuff[0] + "?"
        punch = stuff[1]
    else:
        setup = j
        punch = "(no punchline lol)"
    return setup, punch

print("=== ALEXA JOKE MACHINE ===")

while True:
    print("\nType 'joke' for a joke, 'quit' to exit")
    cmd = input("> ").lower().strip()

    if cmd == "quit":
        print("bye ig")
        break

    if cmd == "joke":
        s, p = getJoke()
        print("\nSetup:", s)

        # wait for user to see punchline
        input("press ENTER for punchline...")
        print("Punchline:", p)

    else:
        print("??? idk that command")

