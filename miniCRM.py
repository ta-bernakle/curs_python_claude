class Client:
    def __init__(self, nom, email):
        self.nom = nom
        self.email = email
    
    def mostrar_info(self):
        return f"Client: {self.nom} - Email: {self.email}"

# Programa interactiu
clients = []

while True:
    print("\n--- MENÚ ---")
    print("1. Afegir client")
    print("2. Veure clients")
    print("3. Sortir")
    
    opcio = input("Tria opció: ")
    
    if opcio == "1":
        nom = input("Nom del client: ")
        email = input("Email: ")
        client_nou = Client(nom, email)  # Creem objecte AMB DADES DE L'USUARI
        clients.append(client_nou)
        print(f"✅ Client {nom} afegit!")
    
    elif opcio == "2":
        for client in clients:
            print(client.mostrar_info())
    
    elif opcio == "3":
        break
