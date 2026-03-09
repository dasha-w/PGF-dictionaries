zin = "dit is een testzin om te testen of dit programma werkt"
zin2 = "dit is een andere zin om te kijken of dat ook werkt"

def woorden_teller(zin_string):
    aantal_woorden = {}

    woorden = zin_string.split()
    for woord in woorden:
        if woord in aantal_woorden:
            aantal_woorden[woord] += 1
        else:
            aantal_woorden[woord] = 1

    return aantal_woorden

print(woorden_teller(zin))
print(woorden_teller(zin2))