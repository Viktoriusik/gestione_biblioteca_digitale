# Parte 3 – Classi e OOP
'''
1. Creare una classe Libro con attributi:
2. titolo
3. autore
4. anno
5. copie_disponibili
'''
# Aggiungere un metodo info() che restituisca una stringa descrittiva del libro.
'''
1. Creare una classe Utente con attributi:
2. nome
3. eta
4. id_utente
'''
# Aggiungere un metodo scheda() che stampi i dati dell’utente.
'''
1. Creare una classe Prestito che colleghi un Utente a un Libro e contenga:
2. utente (oggetto Utente)
3. libro (oggetto Libro)
4. giorni (numero di giorni del prestito)
'''
# Aggiungere un metodo dettagli() che stampi tutte le informazioni sul prestito.

# Soluzione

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