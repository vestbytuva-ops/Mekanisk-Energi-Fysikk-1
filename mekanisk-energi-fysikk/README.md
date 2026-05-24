#Disse linjene fikk jeg hjelp fra Claude for å få til riktig. 

#Lager en modell for hvordan høyden til kula ville vært uten energitap. 
#Start og slutthøyden er 0,40m fordi kula i en ideell situasjon ville kommet tilbake til samme høyde som den startt fra.

h_modell = 0.40 * np.abs(np.cos(np.pi * x))

#Lager en modell for den faktiske bevegelsen med energitap, før x=0.5 går kula ned fra 0,40m til 0m og etter x=0.5 går kula opp igjen men bare til 0,30m. Siden noe av energien har gått tapt til friksjon, lyd og varme. 

h_virkelig = np.where(
    x <= 0.5,
    0.40 * np.abs(np.cos(np.pi * x)),
    0.30 * np.abs(np.cos(np.pi * x))
)

Først prøvde jeg å bruke en andregradsfunksjon, men kurven så ikke helt ut som kulebanen i forsøket. Den viste riktig nok at kula gikk ned og opp igjen, men formen ble litt kunstig. Derfor brukte jeg heller en cosinusfunksjon med π, fordi den ga en jevnere bue som lignet mer på banen. Dette fikk jeg ikke til alene så jeg fikk hjelp av Claude for å skrive dette.