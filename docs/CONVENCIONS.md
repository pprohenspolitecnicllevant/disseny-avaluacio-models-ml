# Convencions del material del MP 5134

## 1. Enfocament

**Es prioritza construir i avaluar models, no la formulació matemàtica.**

L'alumnat ve de programació (POO) i el que ha de saber fer és muntar el flux
complet i decidir amb criteri, no derivar fórmules. La programació ho recull
explícitament: el perceptró s'explica «de manera visual i sense desenvolupament
matemàtic» i el gradient boosting «sense entrar en la formulació matemàtica».

Conseqüències pràctiques:

- Els hiperparàmetres s'expliquen **empíricament i visualment**: dibuixar la
  frontera, escombrar valors i mirar què passa.
- La fórmula, si apareix, arriba **després** de la intuïció i mai com a requisit
  per entendre la cel·la següent.
- Referència de fons del docent: Aurélien Géron, *Hands-On Machine Learning with
  Scikit-Learn and PyTorch*. El curs en segueix l'esperit pràctic.

## 2. Entorn

- **Google Colab.** Res d'instal·lacions locals ni d'entorns virtuals.
- Les dades es carreguen sempre **per URL raw de GitHub**, mai amb fitxers
  locals ni `files.upload()`. L'alumnat no toca claus d'API ni fitxers.
- Cada notebook declara la font en una constant a la primera cel·la de codi:

  ```python
  URL_DADES = "https://raw.githubusercontent.com/.../meteo_palma.csv"
  ```

  Així, si canvia la ubicació de les dades, només cal tocar una línia per
  notebook.

## 3. Redacció

- **En català.**
- To explicatiu i **prosa contínua**, no llistes de passos. Els notebooks han de
  poder fer de guió de les explicacions de classe.
- **Cada cel·la de codi va acompanyada d'una cel·la de text que l'explica.** La
  càrrega de markdown és alta a propòsit.
- **Referències creuades explícites a altres UT** («hi tornarem a la UT3»,
  «això és exactament la UT7»), per donar continuïtat al curs i perquè
  l'alumnat sàpiga que un fil obert es tancarà.
- Els conceptes s'introdueixen **al punt on fan falta**, no en un bloc de
  vocabulari inicial.
- **El símbol de dòlar s'escriu `\$` a les cel·les markdown** (`500.001 \$`).
  Colab llegeix el text que queda entre dos `$` com una fórmula LaTeX i el pinta
  en cursiva matemàtica, sense espais. Dins de codi inline i a les cel·les de
  codi es deixa tal com és.

## 4. Estructura d'un notebook

1. Capçalera: codi i nom del notebook, mòdul, UT.
2. **Què farem avui** i, si escau, les preguntes que s'han de saber respondre en
   acabar.
3. Desenvolupament: codi + explicació, alternats, amb **pauses «Ara tu»**
   intercalades (unes tres per notebook), lligades a la secció que s'acaba
   d'explicar, perquè l'alumnat no passi una sessió sencera escoltant abans de
   posar-hi les mans. Van numerades com a exercicis i formen part de l'entrega.
   **Des de la UT4, les pauses són llargues** (uns 30-40 minuts) i es fan en grup:
   cada una planteja un encàrrec amb decisions a prendre i acaba comparant els
   resultats amb un altre grup. Els blocs d'explicació són curts, d'uns 15-20
   minuts, i cada notebook ocupa una sessió. A les UT1-UT3 eren exercicis curts.
4. **Exercicis finals**, els que demanen el notebook sencer. La numeració
   continua la de les pauses. Des de la UT4, com a molt un, perquè la feina és a
   les pauses.
5. **Per al debat de classe**, quan la unitat s'hi presta.

## 5. Nomenclatura

- Carpetes: `UTnn-Nom_de_la_unitat` (p. ex. `UT01-Entorn_de_treball_primer_model`).
- Notebooks: `NB_u_n_titol_curt.ipynb`, on `u.n` és la numeració que fixa la
  programació (NB 1.1, NB 1.2, NB 2.1…).
- Dins de cada UT, una subcarpeta per dataset quan n'hi hagi més d'un.

## 6. Criteris pedagògics recurrents

- **Executar primer, entendre després.** El NB «primer model» arrenca amb un
  bloc complet que l'alumnat executa sense entendre, i després es desmunta.
- **Sempre un model de referència.** `DummyRegressor` i `DummyClassifier`
  apareixen ja a la UT1: un R2 o un percentatge d'encerts no volen dir res sense
  un punt de comparació.
- **Mirar casos concrets abans que el número global.** Taula de real contra
  predit abans de la mètrica.
- **Gràfics d'una o dues línies.** `seaborn` i les utilitats de scikit-learn
  (`DecisionBoundaryDisplay`, `ConfusionMatrixDisplay`, `RocCurveDisplay`). Si cal
  una funció llarga de dibuix o de filtratge, va feta i l'alumnat només la fa
  servir; si les dades s'han de filtrar molt, es prepara un CSV a part.
- **Dades mesurades, no imputades.** Vegeu [DATASETS.md](DATASETS.md).
- **Casos d'empresa (des de la UT5).** L'alumnat farà les pràctiques (FEMPO) en empreses de
  la zona i hi ha de demostrar que sap treure valor de les seves dades. Per això els
  exercicis s'orienten a encàrrecs realistes que una empresa podria fer-li, dels sectors forts
  de la comarca: turisme i hostaleria, TI i telecomunicacions, construcció, i serveis
  administratius, econòmics i fiscals.
  - Les **empreses són inventades** (Picaporta, Ca Nostra Lloguers, Hotels Cala Llevant). No
    s'atribueixen dades ni casos a cap empresa real; les reals, si de cas, es comenten de
    paraula a classe. Les dades són reals d'un altre lloc, amb llicència i dient-ne l'origen,
    o simulades, i el notebook ho diu.
  - Cada cas acaba en el **valor per a l'empresa**: una xifra que el client entengui (de les
    1.000 reserves amb més risc, quantes es cancel·len) i un missatge sense paraules tècniques
    amb una acció concreta.
  - Amb dades en taula, el random forest i el gradient boosting són **el primer que es prova**,
    tant per classificar com per predir un número, i el material ho diu així.
  - Els exemples lúdics continuen tenint lloc on no hi ha un cas d'empresa natural.
