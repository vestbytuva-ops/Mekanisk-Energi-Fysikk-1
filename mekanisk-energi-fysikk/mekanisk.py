import numpy as np #jeg bruker dette for å hente inn arrays fra biblioteket.
import matplotlib.pyplot as plt #henter verktøyet for graftegner fra biblioteket. 

#Start og slutt høydene i forsøket som ble gjennomført (bruker gjennomsnittlig sluttverdi).
h_start = 0.40  
h_slutt = 0.30   

#lager en array med 200 verdier mellom 0 og 1 og et høyere linspace verdi vil gi en smoothere graf.
x = np.linspace(0, 1, 200)

#beregner slutthøyden uten å tenke på de konservative kreftene.

h_modell = 0.40 * np.abs(np.cos(np.pi * x))

#beregner den faktiske slutthøyden med tanke på de konservative kreftene.
h_virkelig = np.where(
    x <= 0.5,
    0.40 * np.abs(np.cos(np.pi * x)),
    0.30 * np.abs(np.cos(np.pi * x))
)

#plotter begge kurvene

plt.plot(x, h_modell, label="Modell uten energitap")
plt.plot(x, h_virkelig, label="Modell basert på målt slutthøyde")


plt.xlabel("Relativ posisjon i banen")
plt.ylabel("Høyde (m)")
plt.title("Simulering av kulebane med og uten energitap")
plt.legend()
plt.grid()
plt.show()