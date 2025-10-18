# Parte 4 – Funzionalità
'''
1. Creare una funzione presta_libro(utente, libro, giorni) che:
2. Verifichi se il libro ha almeno 1 copia disponibile
3. Se sì → riduca il numero di copie e crei un nuovo oggetto Prestito
4. Se no → stampi un messaggio di errore
5. Simulare almeno 3 prestiti con utenti e libri diversi.
6. Stampare a video:
'''
# L’elenco aggiornato delle copie disponibili per ciascun libro
# I dettagli di ogni prestito effettuato

# Soluzione

from Parte3 import Libro, Utente, Prestito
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
# I dettagli di ogni prestito effettuato