---
pdf_options:
  format: a4
  margin: 30mm 20mm
  printBackground: true
  headerTemplate: |-
    <style>
      section {
        margin: 0 auto;
        font-family: system-ui;
        font-size: 8px;
        color: lightgrey;
      }
    </style>
    <section>
      ESGI AL M2 - Infrastructure as Code - Quentin FLEURENT-NAMBOT - 28/11/2026
    </section>
  footerTemplate: |-
    <section>
      <div>
        Page <span class="pageNumber"></span>
        sur <span class="totalPages"></span>
      </div>
    </section>
---
<style>
panel {
  display: block;
  background: #c2e1f1;
  padding: 10px 20px;
  border-radius: 5px;
  margin-top: 10px;
  margin-bottom: 10px;
}

a {
  color: #0288d1 !important;
}

strong {
  color: #0288d1 !important;
}
</style>

# TP 2

**Attention, ceci est un TP noté**. Voici quelques règles :
* C'est un TP classique : vous avez le droit de communiquer, travailler ensemble, utiliser internet, demander de l'aide au professeur, etc.
* Vous pouvez vous entraider, mais ne vous donnez pas les réponses ou du code directement. 
* Prenez le temps de lire chaque question en entier sinon vous risquez de rater des informations.

**Rendu** : 
* Tout le TP se fait dans le dossier `tp2/` de votre repo github (un repo par élève, commun à tous les TP). Les chemins de l'énoncé (`reponses/`, `source_code/`) sont relatifs à ce dossier.
* **À minima un commit par question** : le commit doit commencer par le numéro de l'exercice et de la question, ex : `e1-q3` - en cas de commit manquant pour une question, elle ne sera pas évaluée.
* L'énoncé n'est pas complet et sera mis à jour progressivement en fonction de votre progression individuelle.

**L'IA dans ce TP :**
* Utiliser une IA est autorisé, voire recommandé
* **Sauf** s'il est explicitement indiqué de ne pas le faire (cf. premières questions du TP)
* L'agent doit être lancé à la racine du repo pour charger le contexte déjà présent.

Dans ce TP, nous allons beaucoup utiliser la librairie [boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) pour interagir avec AWS. Cette librairie python offre l'avantage d'être très complète (on peut tout faire avec), ce qui peut rendre la documentation un peu dure à lire par moments. Le plus simple pour lire la documentation : 
* Chercher la fonction souhaitée 
* Dans la section `Request syntax`, voir le type des attributs, et dans la section `Parameters` les paramètres obligatoires sont marqués `[REQUIRED]`


## Exercice 1
Le but de cet exercice est de reprendre celui du TP1, mais de le faire intégralement en IaC impérative avec des scripts python.

### Partie A

**Pour les questions suivantes : n'utilisez pas une IA pour écrire le code, mais vous pouvez en utiliser une pour des questions, chercher de la doc, etc.**

Pour pouvoir déployer une lambda, il faut nécessairement avoir son code source au format `.zip` déjà existant. Pour des raisons de maintenance, on souhaite que ce code source soit disponible sur un bucket S3.
Pour pouvoir créer la lambda, il va donc falloir d'abord créer un bucket S3, déposer le code source dessus, et enfin créer la lambda.

1. **Créer un fichier `create.py`**, importer boto3, et créer un client S3 (voir TP1 pour la création d'une session boto3 et d'un client. Attention à bien définir la région de Paris : `eu-west-3`). (**Penser à commit le code dès cette étape - chaque question doit avoir son commit**)

⚠️ **Aucune clé AWS ne doit apparaître dans le code ni dans le repo** : contrairement au TP1, on ne passe plus `aws_access_key_id` / `aws_secret_access_key` à la session. Les identifiants sont stockés dans le fichier `~/.aws/credentials` (en dehors du repo), sous un profil nommé `esgi`, et la session boto3 utilise ce profil (argument `profile_name`). **Une clé commitée = question non évaluée.**
> 💡 Pour cette étape uniquement, **vous pouvez utiliser une IA pour vous aider à créer le fichier `~/.aws/credentials`** (format du fichier, commande `aws configure --profile esgi`). Ne collez jamais vos clés dans la conversation : saisissez-les vous-même dans le fichier ou dans la commande.
2. En utilisant les bonnes méthodes boto3, **créer un bucket `esgi-paris-al-m2-iac-{username}-tp2`** (avec votre UserName en _minuscule_) et lui ajouter les tags :
* `school = esgi`
* `promotion = al-m2`
* `user = {UserName}`

⚠️  Pour créer le bucket, il faut obligatoirement définir explicitement la région où on va le créer.
> 💡 Comme on est dans un langage de programmation, on peut facilement variabiliser des choses telles que le nom du bucket pour éviter de la redondance !


Lancer le code et vérifier sur AWS que les ressources ont bien été créées.

3. Modifier le script pour **uploader le fichier `source_code_paris.zip` sur le bucket** (fichier disponible dans le répo github). Lancer le script et vérifier que le fichier est bien sur le bucket.
4. Relancer le script une deuxième fois : une erreur apparaît. Modifier le fichier `reponses/reponses.txt` pour expliquer ce qui se passe.
5. **Modifier le script pour qu'il fonctionne** : l'objectif est qu'il soit idempotent (on peut le relancer autant de fois que voulu, le résultat est toujours le même et il n'y a pas d'erreur)

> 💡 Il existe plusieurs façons de savoir si un bucket existe déjà.
> **Dans `reponses/reponses.txt`, justifier la solution implémentée et décrire les autres solutions envisagées.**


**Partie A terminée - Aller voir l'enseignant à son bureau après avoir bien push votre code pour obtenir la suite**
