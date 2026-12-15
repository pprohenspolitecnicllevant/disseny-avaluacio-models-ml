# Context del projecte

Aquest repositori és **material docent**, no programari. Conté els notebooks de
Google Colab del mòdul professional **5134 — Disseny i avaluació de models basats
en aprenentatge automàtic** (cicle IAD41, especialització en IA i Big Data,
Politècnic Llevant, curs 2026-27).

Abans de tocar res, llegeix:

- **[docs/PLANIFICACIO.md](docs/PLANIFICACIO.md)** — programació didàctica:
  220 h, 11 UT, resultats d'aprenentatge, criteris d'avaluació de cada unitat i
  quins notebooks li toquen. És el bolcat del full de càlcul oficial del centre.
- **[docs/CONVENCIONS.md](docs/CONVENCIONS.md)** — com s'escriu el material:
  enfocament pràctic (no matemàtic), català, Colab, estructura de cada notebook.
- **[docs/DATASETS.md](docs/DATASETS.md)** — quins conjunts de dades es fan
  servir a cada unitat i per què es van descartar els altres.

## Regles ràpides

- El material es redacta **en català**.
- **L'enfocament és pràctic**: construir i avaluar models, no derivar fórmules.
- Els notebooks s'executen a **Colab** i carreguen les dades **per URL raw de
  GitHub**, mai amb fitxers locals.
- **Des de la UT5, els exercicis són casos d'empresa realistes** dels sectors de la zona,
  amb empreses inventades: l'alumnat farà pràctiques i ha de saber treure valor de les dades
  d'una empresa. Vegeu «Casos d'empresa» a `docs/CONVENCIONS.md`.
- **Cada cel·la de codi porta la seva cel·la d'explicació.** Els notebooks fan de
  guió de classe, així que la càrrega de markdown és alta a propòsit.
- Si canvies la planificació, **actualitza també el full de càlcul** — la font de
  veritat administrativa és aquell, i `docs/PLANIFICACIO.md` n'és el reflex.
- **Aquest repositori és públic i l'alumnat el llegeix.** Els exercicis hi van amb
  l'enunciat, però **cap solució**: els solucionaris s'escriuen al repositori
  privat bessó (`../disseny-avaluacio-models-ml-solucions`) i arriben a l'alumnat
  per Google Classroom després del termini d'entrega. El `.gitignore` bloqueja
  `*_solucions*.ipynb` com a xarxa de seguretat.

## Estructura

```
UTnn-Nom_de_la_unitat/
  <dataset>/
    NB_u_n_titol.ipynb
    dades.csv
docs/
```
