import socket
import os

location = '/Users/valen/Documents/nas_app_py'

#<--- server --->

def serv():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 5000))
    server.listen(5)
    print("Serveur en écoute...")

    client, addr = server.accept()
    print("Connexion de", addr)

    data = client.recv(1024)
    print("Reçu :", data.decode())
    texte = requete(data.decode())
    perm = permition(texte[0], texte[1], texte[3])
    print(texte)
    if perm:
        m= commande(texte[3], texte[2])
        if m == "import_ok":
            client.send(b"import_ok")
            with open(("1"+texte[2][0]), "wb") as f:
                data = client.recv(1024)
                f.write(data)
        elif m == "download_ok":
            client.send(b"download_ok")
            with open((texte[2][0]), "rb") as f:
                data = f.read()
                client.send(data)
        else :
            client.send(str(m).encode())
        client.close()
        server.close()
        return
    else :
        client.send(b"NON")
        client.close()
        server.close()
        return 

#<--- verification et separation de la requete --->

def separateur():
    texte = open("texteCSV.csv", "r").readlines()
    res = []
    for i in range(len(texte)):
        res.append([])
        mot = ''
        for l in texte[i] + ',':
            if l == ',':
                res[i].append(mot)
                mot = ''
            elif l != ' ':
                mot += l
        fin = res[i][2][len(res[i][2])-1:len(res[i][2])]
        if fin == '\n':
            res[i][2] = res[i][2][:len(res[i][2])-1]
    return res

def permition(nom:str, mdp:str, perm:str)->bool:
    fichier = separateur()
    if perm in ['download', 'sup', 'get', 'rename', 'folder', 'import']:
        for i in range(len(fichier)):
            if (fichier[i][0] == nom) and (fichier[i][1] == mdp) and (perm in fichier[i][2]):
                return True
    return False

def requete(recu:str):
    res = []
    mot = ''
    for r in recu + '/':
        if r == '/':
            res.append(mot)
            mot = ''
        else :
            mot += r
    mot = ''
    res2 = []
    for t in res[2]+',':
        if t == ',':
            res2.append(mot)
            mot = ''
        if t == ':':
            res.append(mot)
            mot = ''
        elif t != ',' and t != ':' :
            mot += t
    res[2] = res2
    return res

#<--- commande --->

def commande(type_com:str, action:list[str]):
    if type_com == "rename" :
        return os.rename(action[0], action[1])
    if type_com == "get":
        if action[0] == '':
            message = os.listdir(path='.')
        else :
            message = os.listdir(path=location+'/'+action[0])
        return message
    if type_com == "download":
        return "download_ok"
    if type_com == "import":
        return "import_ok"
    if type_com == "sup":
        for a in action:
            if "." in a:
                os.remove(os.path.join(location, a))
            else :
                os.rmdir(os.path.join(location, a))
    if type_com == "folder":
        for a in action:
            os.mkdir(os.path.join(location, str(a)))

#<--- main --->
if __name__ == '__main__':
    for i in range(3):
        serv()