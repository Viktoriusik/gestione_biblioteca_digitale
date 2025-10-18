# Parte1
titolo = "The Art of Computer Programming"
copie = 4
prezzo_medio = 225.00
stato = True
print(f"'{titolo}' ha {copie} copie disponibili, con un prezzo medio di {prezzo_medio} euro. \nÈ disponibile? - {stato}")
# Parte2
titoli = ["The Art of Computer Programming", 
          "Introduction to Algorithms", 
          "Design Patterns: Elements of Reusable Object-Oriented Software",
          "The Pragmatic Programmer",
          "Clean Code"]
dizionario = {"The Art of Computer Programming": 4,
              "Introduction to Algorithms": 12,
              "Design Patterns: Elements of Reusable Object-Oriented Software": 7,
              "The Pragmatic Programmer": 8,
              "Clean Code": 15}
utenti = {"Marco Rossi",
          "Giulia Russo",
          "Francesco Ferrari",
          "Maria Bianchi",
          "Alessandro Colombo",
          "Laura Ricci",
          "Andrea Romano",
          "Chiara Gallo",
          "Matteo Conti",
          "Sara Marino"}
# Parte3
class Libro:
    def __init__(self, titolo, autore, anno, copie_disponibili):
        self.titolo = titolo
        self.autore = autore
        self.anno = anno
        self.copie_disponibili = copie_disponibili
    def info(self):
        return f"'{self.titolo}' è un libro scritto da {self.autore} nel {self.anno}. \nAttualmente sono disponibili {self.copie_disponibili} copie. "
class Utente:
    def __init__(self, nome, eta, id_utente):
        self.nome = nome
        self.eta = eta
        self.id_utente = id_utente
    def scheda(self):
        print(f"L’utente si chiama {self.nome}, ha {self.eta} anni e il suo ID utente è {self.id_utente}.")
class Prestito:
    def __init__(self, utente, libro, giorni):
        self.utente = utente
        self.libro = libro
        self.giorni = giorni
    def dettagli(self):
        print(f"L’utente {self.utente.nome}, di {self.utente.eta} anni, con ID utente {self.utente.id_utente}, ha preso in prestito il libro '{self.libro.titolo}' scritto da {self.libro.autore} nel {self.libro.anno}. \nSono disponibili {self.libro.copie_disponibili} copie e il prestito ha una durata di {self.giorni} giorni.")
# Parte4
def presta_libro(utente, libro, giorni):
    if libro.copie_disponibili > 0:
        libro.copie_disponibili -= 1
        nuovo_prestito = Prestito(utente, libro, giorni)
        return nuovo_prestito
    else:
        print("ERRORE: Il libro non ha copie disponibili!")
utente1 = Utente("Marco Rossi", 18, "MR01")
utente2 = Utente("Giulia Russo", 23, "GR02")
utente3 = Utente("Francesco Ferrari", 55, "FF03")
libro1 = Libro("The Art of Computer Programming", "Donald E.Knuth", 1968, 4)
libro2 = Libro("Introduction to Algorithms", "Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest e Clifford Stein", 1990, 12)
libro3 = Libro("Design Patterns: Elements of Reusable Object-Oriented Software", "Erich Gamma, Richard Helm, Ralph Johnson e John Vlissides", 1994, 7)
simulazione1 = presta_libro(utente1, libro1, 8)
simulazione2 = presta_libro(utente2, libro2, 11)
simulazione3 = presta_libro(utente3, libro3, 25)
print(f'''L’elenco aggiornato delle copie disponibili per ciascun libro:
'{libro1.titolo}': {libro1.copie_disponibili}
'{libro2.titolo}': {libro2.copie_disponibili}
'{libro3.titolo}': {libro3.copie_disponibili}''')
simulazione1.dettagli()
simulazione2.dettagli()
simulazione3.dettagli()