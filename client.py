import socket

def client(identifiant, mdp, commande):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", 5000))
    
    message = f"{identifiant}/{mdp}/{commande}".encode()

    client.send(message)
    data = client.recv(1024)
    try:
        text = data.decode()
        print("Réponse :", text)
    except UnicodeDecodeError:
        print("Réponse binaire reçue (fichier)")
    mot = ''
    res = []
    for c in commande + ':':
        if c == ':':
            res.append(mot)
            mot = ''
        else :
            mot += c
    if data.decode() == "import_ok":
        with open(res[1], "rb") as f:
            data = f.read()
            client.send(data)
    if data.decode() == "download_ok":
        with open(("1"+res[1]), "wb") as f:
            data = client.recv(1024)
            f.write(data)
    client.close()

#'Val2/1234/rename:ancien_nom.txt,nouveau_nom.txt'

if __name__ == '__main__':
    
    identifiant = input("l'identifiant : ")
    mdp = input("MDP : ")
    commande = input("commande : ")
    client(identifiant, mdp, commande)
    
    '''
    identifiant = "Val"
    mdp = "1234"
    commande = "folder:test_dos"
    client(identifiant, mdp, commande)
    
    commande = "rename:test_dos,nouveau_test"
    client(identifiant, mdp, commande)
    
    commande = "sup:nouveau_test"
    client(identifiant, mdp, commande)
    '''
    