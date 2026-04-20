# RemoteOps Server

Backend serveur pour l’application Android **RemoteOps**.

Ce serveur permet à l’application Android d’exécuter des actions d’administration simples via **Ansible** :
- Ping localhost
- Status serveur
- Espace disque
- CPU / Charge
- Mémoire

---

## Prérequis

- Debian / Ubuntu
- Python 3
- Ansible installé
- Accès réseau entre le téléphone Android et le serveur
- Port `8000` accessible

---

## Installation

### 1. Installer Ansible

```bash
sudo apt update
sudo apt install ansible -y

### 2. Installer pip et les dépendances Python

sudo apt install python3-pip -y
pip3 install -r requirements.txt

### Fichiers du projet

Le dossier contient :

main.py : API FastAPI
inventory : inventaire Ansible
ping.yml : test ping
status.yml : statut serveur
disk.yml : espace disque
cpu.yml : charge CPU
memory.yml : mémoire
requirements.txt : dépendances Python

### Lancer le serveur

Depuis le dossier du projet :

cd /root/remoteops-server
uvicorn main:app --host 0.0.0.0 --port 8000

### Vérifier que le serveur fonctionne

curl http://127.0.0.1:8000/actions

Résultat attendu :

{"actions":[{"id":"ping","label":"Ping localhost"},{"id":"status","label":"Status serveur"},{"id":"disk","label":"Espace disque"},{"id":"cpu","label":"CPU / Charge"},{"id":"memory","label":"Mémoire"}]}

### Utilisation avec l’application Android

Dans l’application Android RemoteOps :

entrer l’adresse IP du serveur
cliquer sur Charger les actions
sélectionner une action

Exemple d’adresse IP : 192.168.1.50

#### Notes importantes
_ L’application Android doit pouvoir joindre le serveur sur le port 8000
_ Si un firewall est actif, autoriser le port 8000
_Si vous utilisez l’émulateur Android Studio, utiliser 10.0.2.2 au lieu de l’adresse IP du PC hôte
_ Pour un vrai téléphone Android, utiliser l’adresse IP réseau du serveur

### Développement

Pour relancer automatiquement le serveur pendant les modifications :
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

### Sécurité

Cette version est un MVP de démonstration.

Avant une utilisation en production, il est recommandé d’ajouter :

authentification
HTTPS
contrôle d’accès
journalisation
restriction des commandes autorisées




