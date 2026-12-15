"""Genera reserves_hotel.csv: reserves d'un hotel de platja, preparades per predir
quines es cancel·laran, per a l'exercici 3 del NB 5.2.

Les dades són reals: és el conjunt «Hotel booking demand» d'Antonio, Almeida i Nunes
(2019), Data in Brief 22, 41-49, https://doi.org/10.1016/j.dib.2018.11.126, amb
llicència CC BY 4.0. Són les reserves amb arribada entre juliol de 2015 i agost de
2017 d'un hotel de platja de l'Algarve (Portugal), el «Resort Hotel» del fitxer.

Fa servir la còpia de TidyTuesday:
https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2020/2020-02-11/hotels.csv

Què hi fa, perquè l'alumnat no s'hagi d'entretenir a filtrar:

- es queda només amb l'hotel de platja (40.060 reserves);
- treu les reserves sense hostes i les de preu negatiu;
- tradueix les columnes al català i en converteix tres de categòriques a 0/1;
- **treu les columnes que filtren la resposta**: l'estat final de la reserva, el
  país (els autors expliquen que sovint no es corregeix fins al check-in, i per això
  les cancel·lades surten gairebé sempre com a Portugal), les places d'aparcament
  (cap reserva amb aparcament no es cancel·la: es demana en arribar), l'habitació
  assignada, els canvis de la reserva i els dies en llista d'espera.

Ús, des de l'arrel del repositori:

    python UT05-Arbres_decisio_random_forest/hotel/preparar_reserves_hotel.py hotels.csv

L'alumnat no l'ha d'executar: el notebook carrega el CSV per URL.
"""

import sys
from pathlib import Path

import pandas as pd

SORTIDA = Path(__file__).resolve().parent / "reserves_hotel.csv"

MESOS = {
    "January": 1, "February": 2, "March": 3, "April": 4, "May": 5, "June": 6,
    "July": 7, "August": 8, "September": 9, "October": 10, "November": 11, "December": 12,
}

original = pd.read_csv(sys.argv[1])
hotel = original[original["hotel"] == "Resort Hotel"].copy()

hotel["children"] = hotel["children"].fillna(0)
hotel["mes"] = hotel["arrival_date_month"].map(MESOS)
hotel["data_arribada"] = pd.to_datetime(dict(
    year=hotel["arrival_date_year"], month=hotel["mes"], day=hotel["arrival_date_day_of_month"]
)).dt.strftime("%Y-%m-%d")

reserves = pd.DataFrame({
    "data_arribada": hotel["data_arribada"],
    "mes": hotel["mes"],
    "antelacio_dies": hotel["lead_time"],               # dies entre la reserva i l'arribada
    "nits_cap_setmana": hotel["stays_in_weekend_nights"],
    "nits_feiners": hotel["stays_in_week_nights"],
    "adults": hotel["adults"],
    "infants": (hotel["children"] + hotel["babies"]).astype(int),
    "preu_nit": hotel["adr"].round(2),                  # preu mitjà per nit, en euros
    "peticions_especials": hotel["total_of_special_requests"],
    "client_repetidor": hotel["is_repeated_guest"],
    "cancel_anteriors": hotel["previous_cancellations"],
    "estades_anteriors": hotel["previous_bookings_not_canceled"],
    "agencia_online": (hotel["market_segment"] == "Online TA").astype(int),
    "reserva_grup": (hotel["market_segment"] == "Groups").astype(int),
    "amb_diposit": (hotel["deposit_type"] != "No Deposit").astype(int),
    "cancelada": hotel["is_canceled"],
})

# Sense hostes o amb preu negatiu: errors del fitxer original
reserves = reserves[(reserves["adults"] + reserves["infants"] > 0) & (reserves["preu_nit"] >= 0)]
reserves = reserves.sort_values("data_arribada", kind="stable")

reserves.to_csv(SORTIDA, index=False)
print(f"{len(reserves)} reserves, {reserves['cancelada'].mean():.1%} cancel·lades -> {SORTIDA.name}")
