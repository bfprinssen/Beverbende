def bot(): 
    b_bot = pakken()
    if b_bot == 10:
        pass
    if b_bot == 11:
        randomKaart = random.randint(0, 3)
        speler2_see[randomKaart] = speler2_get[randomKaart]
        pass
    if b_bot < 5:
        veranderKaart = max(speler2_see)
        speler2_get[speler2_see.index(veranderKaart)] = gepakteKaart
        pass
    if stapel < 5:
        veranderKaart = max(speler2_see)
        speler2_get[speler2_see.index(veranderKaart)] = stapel
        pass
    print(f"Ai zijn kaarten: {speler2_get[0]} | {speler2_get[1]} | {speler2_get[2]} | {speler2_get[3]}")
    print(f"Ai zijn zichtbare kaarten: {speler2_see[0]} | {speler2_see[1]} | {speler2_see[2]} | {speler2_see[3]}")
    print("De computer heeft een kaart gepakt")