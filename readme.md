# LITRevu

LITRevu est une application web développée avec **Django** permettant à une communauté d'utilisateurs de demander et de publier des critiques de livres et d'articles.

Ce projet a été réalisé dans le cadre de la formation **Développeur d'application Python** d'OpenClassrooms.

## Fonctionnalités

L'application permet à un utilisateur de :

* créer un compte et se connecter ;
* consulter un flux personnalisé de publications ;
* créer des tickets pour demander une critique sur un livre ou un article ;
* publier une critique en réponse à un ticket existant ;
* créer simultanément un ticket et sa critique ;
* attribuer une note de 0 à 5 à une critique ;
* modifier et supprimer ses propres tickets et critiques ;
* consulter l'ensemble de ses publications ;
* suivre d'autres utilisateurs ;
* se désabonner d'un utilisateur ;
* consulter ses abonnements et ses abonnés.

Le flux d'un utilisateur regroupe ses propres publications ainsi que celles des utilisateurs auxquels il est abonné.

## Technologies utilisées

* Python
* Django
* HTML5
* CSS3
* SQLite

## Installation

### 1. Cloner le dépôt

```bash
git clone <https://github.com/Armand310888/litrevu.git>
cd <project_9_LITRevu/litrevu>
```

### 2. Créer un environnement virtuel

Sous Linux ou macOS :

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Sous Windows :

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Appliquer les migrations

Placez-vous dans le répertoire contenant `manage.py`, puis exécutez :

```bash
python manage.py migrate
```

### 5. Lancer le serveur de développement

```bash
python manage.py runserver
```

L'application est alors accessible à l'adresse indiquée par Django dans le terminal, par défaut :

```text
http://127.0.0.1:8000/
```

## Utilisation

Après avoir lancé l'application, créez un compte depuis la page d'inscription ou connectez-vous avec un compte existant.

Une fois authentifié, vous pouvez accéder aux principales sections de l'application :

* **Flux** : consulter vos publications et celles des utilisateurs suivis ;
* **Posts** : consulter vos propres tickets et critiques ;
* **Abonnements** : suivre d'autres utilisateurs et consulter vos abonnements et abonnés.

Depuis le flux, vous pouvez également demander une nouvelle critique ou publier une critique.

## Structure du projet

Le projet est principalement organisé autour de deux applications Django :

```text
litrevu/
├── authentication/     # Gestion des utilisateurs et de l'authentification
├── feed/               # Tickets, critiques, abonnements et flux
├── litrevu/            # Configuration du projet Django
├── templates/          # Templates communs
├── manage.py
└── requirements.txt
```

L'application `authentication` gère notamment l'inscription et l'authentification des utilisateurs.

L'application `feed` contient la logique métier principale de LITRevu : tickets, critiques, publications, abonnements et génération du flux.

## Modèles principaux

### Ticket

Un ticket représente une demande de critique. Il contient notamment :

* un titre ;
* une description ;
* une image facultative ;
* l'utilisateur qui l'a créé ;
* sa date de création.

### Review

Une critique est associée à un ticket. Elle contient notamment :

* un titre ;
* une note comprise entre 0 et 5 ;
* un texte ;
* son auteur ;
* sa date de création.

### UserFollows

Ce modèle représente la relation d'abonnement entre deux utilisateurs.

Il permet de déterminer les utilisateurs suivis et de construire le flux personnalisé de chaque utilisateur.

## Sécurité et permissions

Les pages principales de l'application nécessitent une authentification.

Les opérations de modification et de suppression sont soumises à un contrôle d'autorisation côté serveur : seuls les auteurs d'un ticket ou d'une critique peuvent modifier ou supprimer leur propre publication.

Les opérations de suppression nécessitent une confirmation et sont effectuées via des requêtes `POST`.

## Qualité du code

Le projet suit les conventions de style Python et utilise **Flake8** pour contrôler la qualité du code.

Pour lancer l'analyse :

```bash
flake8
```

## Auteur

Projet réalisé par **Armand** dans le cadre du parcours **Développeur d'application Python** d'OpenClassrooms.
