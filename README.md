PreEnregistrement Module
Description

Le module PreEnregistrement permet de gérer le pré-enregistrement des bénéficiaires terrain.
Il est intégré à l’application Core MIS avec Django et PostgreSQL, et déployé dans un environnement Docker.

Fonctionnalités principales :

Création et gestion des pré-enregistrements (draft, validated, rejected)

Détection des doublons (exacte et approximative)

Import CSV batch avec encodages UTF-8 / Latin-1, prénoms multiples, dates variées, téléphones standardisés

Filtrage par colline et validation via API REST

Installation & Exécution avec Docker

Cloner le projet

git clone <votre-repo-url>
cd <votre-projet>


Construire l’image Docker

docker build -t preenregistrement-app .


Lancer le conteneur

docker run -d -p 8000:8000 preenregistrement-app


Accéder à l’application

API REST disponible sur : http://localhost:8000/v1/api/preregistrepreregistre/

API Endpoints
Endpoint	Méthode	Description
/v1/api/preregistrepreregistre/	GET	Liste tous les pré-enregistrements
/v1/api/preregistrepreregistre/	POST	Crée un pré-enregistrement
/v1/api/preregistrepreregistre/{id}/	GET	Récupère un pré-enregistrement
/v1/api/preregistrepreregistre/{id}/	PUT/PATCH	Met à jour un pré-enregistrement
/v1/api/preregistrepreregistre/{id}/valider/	POST	Valide un pré-enregistrement
/v1/api/preregistrepreregistre/batch_upload/	POST	Import CSV batch
/v1/api/preregistrepreregistre/by_colline/?colline={id}	GET	Liste par colline
Usage CSV

Encodage : UTF-8 ou Latin-1

Colonnes : nom, prenoms, date_naissance, colline_code, telephone

Prénoms multiples : séparés par ; ou ,

Dates : 24/10/2025, 24/10/2024, "vers 19h00"

Téléphones : standardisation automatique en +25779147982

Exemple CSV :

nom,prenoms,date_naissance,colline_code,telephone
Nkurunziza,Jean Pierre;Marie,12/05/1985,COL001,+25771234567
Uwizeyimana,Ange,vers 1990,COL002,0781234567

Management Command

Importer un CSV via CLI :

python manage.py import_pre_enregistrements path/to/file.csv


Retour attendu : liste des enregistrements créés et des doublons détectés.


NB. i j ai test tous les API sur l'evironement main comme j' etais pas sur l'em
nvironemnt lunix la version docker que que j'ais ne m apa permit do test mes code sous docker maos je crois a mes codes.