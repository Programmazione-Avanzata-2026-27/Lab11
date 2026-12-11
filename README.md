# Lab 11 - Soluzione

#### Argomenti

- Utilizzo di Grafi
- Utilizzo della libreria [NetworkX](https://networkx.org/) (suggerita v3.5)
- Visita e ricerca delle componenti connesse

---
> **❗ ATTENZIONE:** 
>  Ricordare di effettuare il **fork** del repository principale, quindi clonare su PyCharm il **repository personale** 
> (https://github.com/my-github-username/Lab11) e non quello principale.
> 
> In caso di dubbi consultare la guida caricata nel lab02: 
> https://github.com/Programmazione-Avanzata-2026-27/Lab02/blob/main/Guida.pdf
>
> Per il setup del database (XAMPP, DBeaver e creazione del database tramite il file `rete_ferroviaria.sql`) fare riferimento alla spiegazione del Lab06.

---

##  Gestione Rete Ferroviaria
In questo laboratorio si richiede di sviluppare un’applicazione Python dotata di interfaccia grafica che analizzi 
le connessioni tra le stazioni ferroviarie nel corso degli anni. I dati provengono dal database fornito, 
denominato `rete_ferroviaria.sql`, che contiene le seguenti tabelle:

- `stazione`: contiene le informazioni inerenti alle stazioni:
  - id
  - nome
  - localita
  - altitudine
  - binari
  - attiva

- `tratta`: contiene le informazioni inerenti alle varie tratte ferroviarie (una tratta è un collegamento
fra due stazioni):
  - id 
  - id_stazione1
  - id_stazione2
  - distanza (in km)
  - tipo (locale, regionale, rapida)
  - durata (hh:mm:ss)
  - anno (di inaugurazione)

![relazione_db.png](img/relazione_db.png)

---
##  Interfaccia
Nel progetto di base, l'interfaccia grafica (file `view.py` e `control.py`) è già implementata con il seguente layout:
![img.png](img/layout.png)
Tuttavia è possibile applicare modifiche se ritenuto necessario.

## ESERCIZIO 1: Costruzione del grafo delle tratte
Considerare, per questo esercizio, solo la prima parte dell'interfaccia inerente al calcolo delle tratte. 
L’applicazione deve permettere di: 
- Inserire un anno compreso tra 1950 e 2024 e premere il pulsante “Calcola tratte”.
- Creare un grafo non orientato e non pesato che rappresenti la rete ferroviaria fino all’anno indicato: 
  - I nodi rappresentano le stazioni collegate da almeno una tratta fino all’anno selezionato. 
  - Gli archi rappresentano una tratta ferroviaria tra due stazioni.
- Stampare:
  - L’elenco delle stazioni, indicando per ciascuna il numero di stazioni collegate direttamente (grado del vertice).
  - Il numero di componenti connesse all’interno della rete ferroviaria.

>💡 **Esempio di Funzionamento**: L’utente inserisce l'anno 1960 e clicca sul pulsante "Calcola tratte". Se l'anno 
> inserito ha un formato non valido o non appartenente all'intervallo indicato l'applicazione mostra un alert. 
> → il programma mostra il numero di componenti connesse del grafo creato e la lista dei nodi (le stazioni). Per ogni
> stazione viene indicato il numero di vicini (grado del vertice)
![esercizio1.png](img/esercizio1.png)

## ESERCIZIO 2: Stazioni raggiungibili 
Partendo dal programma sviluppato nell’Esercizio 1, aggiungere la funzionalità “Stazioni raggiungibili”: 
Considerare, per questo esercizio, anche la seconda parte dell'interfaccia, la quale contiene:
- Un `Dropdown` per scegliere una stazione tra quelle presenti nel grafo.
- Un `Button` "Stazioni raggiungibili" per visualizzare le stazioni raggiungibili.
Facendo click sul pulsante, l'applicazione deve visualizzare in basso tutte le stazioni raggiungibili a partire dalla stazione 
selezionata. Queste stazioni corrispondono alla componente connessa associata alla stazione scelta.

### Tecniche possibili per la ricerca dei nodi raggiungibili
- **Metodi NetworkX**: `dfs_tree()`, `bfs_tree()` 
- **Algoritmo ricorsivo DFS** 
- **Algoritmo iterativo** con liste `visitati` e `da_visitare`:
  - Inizia inserendo la stazione scelta in `da_visitare`
  - Estrae i nodi, aggiunge i vicini non visitati in `visitati`
  - Termina quando `da_visitare` è vuota 

❗❗❗ **ATTENZIONE**: testare almeno due tecniche per confronto. 

>💡 **Esempio di Funzionamento**: Dopo aver eseguito le istruzioni dell'Esercizio 1, l'utente seleziona la stazione
> "Albaverde" dal dropdown, quindi clicca sul pulsante "Stazioni raggiungibili". → il programma mostra il 
> numero di stazioni raggiungibili a partire da "Albaverde" e le elenca una per una.
![img.png](img/esercizio2.png)

## 💡 Suggerimenti Pratici
- Tutta la documentazione della libreria `NetworkX` è disponibile al seguente link: [`networkx_documentazione`](https://networkx.org/documentation/stable/#python).
- Funzioni utili: `nx.Graph()`, `dfs_tree()`, `bfs_tree()`, `neighbors()`, `connected_components()`
- Strutture dati utili per la risoluzione dell'algoritmo iterativo: `deque()` disponibile nel package 
[`collections`](https://docs.python.org/3/library/collections.html)

## Materiale Fornito
Il repository del Lab11 è organizzato con la struttura ad albero mostrata di seguito e contiene tutto il necessario per 
svolgere il laboratorio:

```code
Lab11/
├── database/
│   ├── __init__.py
|   ├── connector.cnf 
|   ├── DB_connect.py 
│   └── dao.py (DA MODIFICARE) 
│
├── model/ (AGGIUNGERE ULTERIORI CLASSI SE NECESSARIE) 
│   ├── __init__.py
│   └── model.py (DA MODIFICARE) 
│
├── UI/
│   ├── __init__.py
│   ├── alert.py
│   ├── controller.py
│   └── view.py
│
├── rete_ferroviaria.sql (DA IMPORTARE)
├── requirements.txt
└── main.py (DA ESEGUIRE)
 ```
