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

3. Relancer le script une deuxième fois : une erreur apparaît. Modifier le fichier `reponses/reponses.txt` pour expliquer ce qui se passe.
4. **Modifier le script pour qu'il fonctionne** : l'objectif est qu'il soit idempotent (on peut le relancer autant de fois que voulu, le résultat est toujours le même et il n'y a pas d'erreur)
5. Modifier le script pour **uploader le fichier `source_code_paris.zip` sur le bucket** (fichier disponible dans le répo github). Lancer le script et vérifier que le fichier est bien sur le bucket.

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

### Partie C

Dans les parties A et B, nous avons créé un script capable de créer des ressources dans plusieurs régions facilement.

Dans cette partie nous allons créer un nouveau script `update.py` capable de modifier ces ressources si elles existent.

10. Identifier les variables de configuration des ressources créées (exemple : version Python). **Créer un fichier de configuration commun pour stocker ces variables et modifier le fichier `create.py` pour les utiliser**. Le but ici est simplement de variabiliser toute la configuration des ressources, et d'utiliser ces variables dans toutes les régions.

11. **Créer un fichier `update.py`** capable de modifier la configuration des ressources. **Modifier la version de Python en 3.14 et l'appliquer aux deux environnements**. Lancer le script puis aller sur la console web AWS pour confirmer que les deux lambdas sont maintenant en 3.14.

12. Essayer de lancer la lambda à Francfort : normalement, elle devrait échouer pour la même raison qu'au TP1 : à cause du timeout. **Modifier la configuration commune pour définir le timeout à 10s et modifier les deux lambdas via le script**. **Vérifier maintenant que la lambda de Francfort marche et enregistrer un screenshot du résultat sous `reponses/q12.png`**.

13. Regarder le code source des deux lambdas. Actuellement, la lambda calcule l'âge d'un user fixe (`uid42`). On souhaite que les lambdas prennent un argument d'entrée correspondant à un user id, et l'utilisent ensuite pour calculer l'âge. Pour éviter de dupliquer le code : **créer un code source Python unique pour les deux lambdas, modifier les scripts existants pour l'utiliser à la création d'une lambda, et pour modifier le code source d'une lambda**. (Attention, modifier le code source ne suffit pas pour le mettre à jour sur la Lambda !)

14. Après la création et la modification, la dernière étape est de gérer la suppression. **Créer un fichier `delete.py` capable de supprimer toutes les ressources d'une région**.

15. On souhaite que chaque fichier soit idempotent, marche sans erreur et soit verbeux. **Modifier les 3 scripts pour ajouter des logs via `print()` expliquant ce qui est fait** puis **s'assurer que les scripts marchent sans erreur peu importe l'état des ressources sur AWS.**

16. L'un des intérêts de l'infrastructure as code est de pouvoir aussi automatiser les tests de l'infrastructure ! **Créer un fichier `tests.py` qui prend un fichier d'env en argument et qui vérifie :**
* Que le bucket existe
* Que le code source est bien présent sur S3
* Que la lambda existe
* Que la lambda peut être appelée et renvoie un résultat

Exemple de tests qui marchent/échouent :

![](assets/example_test_ok.png)
![](assets/example_test_ko.png)

**Partie C terminée - Aller voir l'enseignant à son bureau après avoir bien push votre code pour obtenir la suite**

## Exercice 2

Dans cet exercice, on se place dans le contexte d'une entreprise qui possède plusieurs environnements (dev, staging et prod), séparés dans des buckets distincts.
On veut déployer des Lambda sur ces différents environnements, avec des configurations spécifiques à chaque fois.

Les buckets S3 ont déjà été créés par une autre équipe.
Pour récupérer automatiquement le nom des buckets (et ne pas avoir besoin de les écrire "en dur" dans notre code), cette autre équipe expose un _state_.
Ce state est stocké dans le bucket `esgi-lyon-al-m2-iac`, sous la clef `public/tp2/s3_state.json`. Il est automatiquement créé et mis à jour par l'autre équipe lorsqu'elle touche à l'infra, ce qui nous permet d'automatiquement récupérer des informations, et de pouvoir facilement s'adapter si l'infra évolue.

Les spécificités de chaque Lambda sont les suivantes : 
* Le nom pour la lambda de prod : `EsgiAlM2{UserName}Exo2`
* Le nom pour la lambda de staging : `EsgiAlM2{UserName}Exo2Preprod`
* Le nom pour la lambda de dev : `EsgiAlM2{UserName}Dev`
* Elles doivent toutes avoir les tags `school = esgi`, `promotion = al-m2` et `user = {UserName}`
* Chacune doit avoir un quatrième tag `env` qui vaut respectivement `prod`, `staging` et `dev`
* Le timeout en prod est de 30s, 10s en staging, 3s en dev
* Le runtime des 3 lambdas est python 3.12
* La lambda de prod doit avoir un alias `main` (pas d'alias pour les autres). L'alias doit correspondre à la version `$LATEST`
* Le handler est `lambda_function.lambda_handler`
* Le rôle est le même pour les trois `arn:aws:iam::815270442346:role/EsgiAlM2Lambda{UserName}Paris`

Le code source des trois lambdas est le même, disponible dans le repo (`source_code/source_code_exo2.zip`), doit être déposé dans chaque bucket sous `{UserName}/lambda_source_code.zip`

Certaines lambdas existent déjà, mais sont mal configurées.

> 💡 Parfois la documentation parle d'`arn` (Amazon Resource Name). Un arn est tout simplement un identifiant unique dans le monde d'une ressource AWS.

1. **Écrire un script `create_or_update.py`** capable de prendre un fichier de config (cf exercice 1) et déployer le code source sur le bon bucket, en récupérant le bon nom de bucket à partir du _state_ déposé par l'autre équipe
2. On veut être capable de générer un _state_ de notre infra, c'est-à-dire un fichier qui contient l'état actuel de l'infrastructure de notre projet (ici, les trois lambdas). Le but de ce fichier est de contenir la configuration existante sur AWS pour chaque fonction. **Écrire un script `generate_state.py` qui regarde l'existence de chaque lambda, et stocke sa configuration dans un fichier .json**
3. Maintenant qu'on a un state, on peut facilement comparer ce qui existe déjà à notre infrastructure cible (voir ci-dessus). **Modifier le script `create_or_update.py`** pour qu'il regarde le state, et s'en serve pour faire les bonnes modifications (créer des ressources, modifier de la configuration, etc.) pour pouvoir atteindre la configuration cible. **Ce script doit aussi modifier le state en cours de route, puisqu'il modifie l'infra**
