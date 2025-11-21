# Dieses Programm fügt 3 Befehle hinzu:
# hallo, sc, summa.

# Aufgabe 1.
# - Kopieren Sie das gesamte Programm in Ihr Minecraft und führen Sie es aus.
# - Probieren Sie alle Befehle aus (Chat öffnen - Taste T), zum Beispiel:
# hallo
# sc
# summa 5 6

# Aufgabe 2
# Fügen Sie einen neuen Befehl hinzu, der anstelle eines Schweins (PIG) eine Kuh (COW) hinzufügt.
# Kopieren Sie dazu den Befehl schwain (sic! sollte schwein sein) und ändern Sie:
# sc - zu einer anderen Zeichenkette, die im Chat eingegeben werden soll.
# schwein - zu einem anderen Funktionsnamen (da das Programm keine Funktionen mit gleichen Namen haben kann).
# Ersetzen Sie PIG durch COW.

# Aufgabe 3
# Fügen Sie einen neuen Befehl hinzu, der a-b ausgibt.
# Kopieren Sie dazu den Befehl summa und ändern Sie ihn (geben Sie ihm einen anderen Namen, ändern Sie die Aktion(en) innerhalb der Funktion).

# Aufgabe 4.
# Fügen Sie einen neuen Befehl hinzu, der a + b * c ausgibt (hier 3 Parameter anstelle von 2).

# Aufgabe 5*.
# a) Fügen Sie einen Befehl hinzu, der den Builder verwendet, um einen Zaun um den Spieler herum zu bauen (Blocktyp: OAK_FENCE).
# b) Platziert 5 Schweine innerhalb des Zauns (verwenden Sie eine Schleife).


# Befehl hallo - gibt den Text "Hallo" aus.
def privet():
    player.say("Hallo!")
player.on_chat("hallo", privet)

# Befehl sc - platziert ein Schwein an der Position des Spielers.
def schwein():
    mobs.spawn(PIG, player.position())
player.on_chat("sc", schwein)

# Befehl summa - gibt die Summe zweier Zahlen auf dem Bildschirm aus.
def summa(a, b):
    player.say(a+b)
player.on_chat("summa", summa)
