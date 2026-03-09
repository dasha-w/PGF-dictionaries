bibliotheek = {
    "The Silent Patient": {
        "auteur": "Alex Michaelides",
        "genre": "Thriller",
        "publicatiejaar": 2019
    },
    "Where the Crawdads Sing": {
        "auteur": "Delia Owens",
        "genre": "Fictie",
        "publicatiejaar": 2018
    },
    "The Night Circus": {
        "auteur": "Erin Morgenstern",
        "genre": "Fantasy",
        "publicatiejaar": 2011
    },
    "Educated": {
        "auteur": "Tara Westover",
        "genre": "Memoir",
        "publicatiejaar": 2018
    },
    "Circe": {
        "auteur": "Madeline Miller",
        "genre": "Fantasy",
        "publicatiejaar": 2018
    }
}

#Je gaat een bibliotheekprogramma maken. Het programma moet de volgende functionaliteiten hebben:
#1. De gebruiker moet boeken kunnen toevoegen aan de bibliotheek. Een boek heeft de volgende eigenschappen:
#   - Naam
#   - Auteur
#   - Genre
#   - Publicatiejaar

#2. De gebruiker moet een lijst van alle boeken in de bibliotheek kunnen opvragen. De lijst moet de volgende informatie bevatten:
#   - Naam
#   - Auteur
#   - Genre
#   - Publicatiejaar

#3. De gebruiker moet een lijst van alle boeken in een bepaald genre kunnen opvragen. De gebruiker moet het genre kunnen invoeren
# en het programma moet alle boeken in dat genre tonen. De lijst moet de volgende informatie bevatten:
#   - Naam
#   - Auteur
#   - Publicatiejaar

#4. De gebruiker moet het programma kunnen stoppen.

#Een paar tips voor het maken van dit programma:
# Als je een keuze menu maakt, kun je een while loop gebruiken die blijft loopen totdat de gebruiker kiest om te stoppen.
# Je keuze menu is eigenlijk een if-elif-else statement. Je kunt de keuze van de gebruiker opslaan in een variabele en
# dan met if-elif-else bepalen wat er moet gebeuren.


print("Welkom bij de bibliotheek!")

while True:
    print(f'Wat wil je doen?\n'
          f'1. Een boek toevoegen\n'
          f'2. Lijst van boeken weergeven\n'
          f'3. Alle boeken binnen een genre weergeven\n'
          f'4. Het programma stoppen')

    keuze = int(input("Maak een keuze: "))

    if keuze == 1:
        boek= input("Wat is de naam van het boek?: ")
        auteur = input("Wat is de naam van de auteur?: ")
        genre = input("Wat is het genre?: ")
        jaar = input("Wat is het publicatiejaar?: ")
        bibliotheek[boek] = {
            "auteur" : auteur,
            "genre" : genre,
            "publicatiejaar": jaar
        }
        print("Boek toegevoegd!")

    if keuze == 2:
        for boek in bibliotheek:
            print(f'---------------------\n'
                  f'Naam: {boek}\n'
                  f'Auteur: {bibliotheek[boek]["auteur"]}\n'
                  f'Genre: {bibliotheek[boek]["genre"]}\n'
                  f'Publicatiejaar: {bibliotheek[boek]["publicatiejaar"]}\n'
            )
        print('\n'
              '---------------------\n'
              'Dat zijn alle boeken!\n'
              '---------------------\n')

    if keuze == 3:
        zoek_genre = input("Op welk genre wil je zoeken?: ")
        print('---------------------\n')
        print(f'Boeken in het genre {zoek_genre}: \n')
        for boek in bibliotheek:
            if bibliotheek[boek]["genre"] == zoek_genre:
                print(f'---------------------\n'
                      f'Naam: {boek}\n'
                      f'Auteur: {bibliotheek[boek]["auteur"]}\n'
                      f'Publicatiejaar: {bibliotheek[boek]["publicatiejaar"]}\n')
        print('---------------------\n')

    if keuze == 4:
        print("Bedankt voor je bezoek!")
        break

    else:
        print("Ongeldige keuze!")