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

### Partie B

**À partir de maintenant** : il est possible d'utiliser une IA pour la suite du TP. Cependant, la session doit être lancée depuis la racine du repo. Si vous utilisez un client en ligne, vous pouvez copier le contenu du fichier `AGENTS.md` comme contexte. L'agent ne répondra pas à des demandes comme "fais la question 2" : le but est de comprendre les questions et de demander à l'agent de faire exactement ce dont vous avez besoin. De plus l'agent vous posera souvent des questions pour s'assurer de votre compréhension.


6. Maintenant que nous avons le code source disponible, il est possible de créer la lambda. **Modifier le script `create.py` pour créer une lambda avec** : 
* FunctionName : `EsgiAlM2{UserName}Tp2Paris`
* Role : `arn:aws:iam::815270442346:role/EsgiAlM2Lambda{UserName}Paris`
* Handler : `<module>.<function>` (point d'entrée de la lambda : c'est un import Python, il faut le nom du fichier puis le nom de la fonction. Regarder dans le code source pour le trouver)
* Runtime : Python 3.13
* Code : Utiliser le zip sur S3 (avec les arguments S3Bucket et S3Key)
* Tags : 
    * `school = esgi`
    * `promotion = al-m2`
    * `user = {UserName}`

**Lancer le script**.

**Vérifier que la lambda marche en l'invoquant directement depuis la console web AWS, faire un screenshot, l'enregistrer sous `reponses/q6.png`**

7. Que se passe-t-il si on relance le script ? **S'assurer que le code est idempotent** (ajouter une ligne dans `reponses.txt` pour dire que c'était déjà ok).

8. On souhaite désormais créer une lambda à Francfort, en gardant un maximum du code existant. Avant de créer la lambda pour l'Allemagne, commencer par identifier les éléments variables d'une région à l'autre. **Créer un fichier de configuration pour stocker les éléments propres à Paris, modifier le code pour utiliser ce fichier de configuration en input du script**.

Seules les informations propres à la région doivent être variabilisées.

9. **Créer un fichier de configuration pour l'Allemagne** (le code source a été commit sur le repo). Lancer le script, vérifier que la lambda a bien été créée à Francfort. Ne pas essayer de lancer la lambda.

**Partie B terminée - Aller voir l'enseignant à son bureau après avoir bien push votre code pour obtenir la suite**
