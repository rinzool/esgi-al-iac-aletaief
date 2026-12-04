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
      ESGI AL M2 - Infrastructure as Code - Quentin FLEURENT NAMBOT - 28/11/2026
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

# TP 3

**Attention, ceci est un TP noté**. Voici quelques règles :
* C'est un TP classique : vous avez le droit de communiquer, travailler ensemble, utiliser internet, demander de l'aide au professeur, etc.
* Vous pouvez vous entraider, mais ne vous donnez pas les réponses ou du code directement.
* Prenez le temps de lire chaque question en entier sinon vous risquez de rater des informations.

**Rendu** :
* Tout le TP se fait dans le dossier `tp3/` de votre repo github, avec **un sous-dossier par exercice** : `tp3/exo1/`, `tp3/exo2/`, `tp3/exo3/`, `tp3/exo4/`. Les réponses écrites vont dans `tp3/reponses/reponses.txt`, les screenshots dans `tp3/reponses/`.
* **À minima un commit par question** : le commit doit commencer par le TP, le numéro de l'exercice et de la question, ex : `tp3-e1-q3` - en cas de commit manquant pour une question, elle ne sera pas évaluée.
* L'énoncé n'est pas complet et sera mis à jour progressivement en fonction de votre progression individuelle.

**L'IA dans ce TP :**
* Utiliser une IA est autorisé, voire recommandé
* **Sauf** s'il est explicitement indiqué de ne pas le faire (cf. partie A)
* L'agent doit être lancé à la racine du repo pour charger le contexte déjà présent.

> Dans tout ce TP, `{UserName}` doit toujours être remplacé par votre nom d'utilisateur AWS

Avant toute chose, il est nécessaire d'avoir _terraform_ installé sur son ordinateur. Pour ça, le plus simple est de suivre la documentation d'installation officielle, ou de suivre les instructions ci-dessous :

https://developer.hashicorp.com/terraform/tutorials/aws-get-started/install-cli#install-cli

---

**Installation sur Windows avec Chocolatey :**

1. Ouvrir un powershell en administrateur
2. Lancer
```
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
```
3. Lancer
```
choco install terraform
```

---

Une fois l'installation faite, la commande suivante devrait afficher les commandes possibles de terraform :

```
terraform -help
```

---

## 1. Création de ressources

### Partie A

**Pour les questions suivantes : n'utilisez pas une IA pour écrire le code, mais vous pouvez en utiliser une pour des questions, chercher de la doc, etc.**

Dans cet exercice (dossier `tp3/exo1/`), on va créer une Lambda et son rôle IAM (ce qui définit ses permissions), qui va interagir avec des objets S3, mais le tout en utilisant uniquement Terraform.

1. Pour pouvoir créer des ressources avec terraform, il faut commencer par définir les providers à utiliser. **Créer un fichier `version.tf` avec le contenu suivant**

```hcl
# Définition des versions et des providers
terraform {
  required_version = "~> 1.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> X.0" # Récupérer la version majeure la plus à jour sur internet
    }
  }
}

# Instanciation du provider AWS à Paris
provider "aws" {
  region  = "eu-west-3"
  profile = "esgi" # Profil défini dans ~/.aws/credentials
}
```

⚠️ **Aucune clé AWS ne doit apparaître dans le code ni dans le repo** : comme au TP2, les identifiants restent dans le fichier `~/.aws/credentials`, sous le profil `esgi`. Le provider peut aussi accepter `access_key` / `secret_key` en clair, mais il ne faut jamais l'utiliser. **Une clé commitée = question non évaluée.**
> 💡 Si le fichier `~/.aws/credentials` n'existe pas encore sur votre machine, **vous pouvez utiliser une IA pour vous aider à le créer** (format du fichier, commande `aws configure --profile esgi`). Ne collez jamais vos clés dans la conversation : saisissez-les vous-même.

Puis **lancer la commande `terraform init`**

2. En suivant la documentation de la ressource [aws_iam_role](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/iam_role), **créer un fichier `iam.tf` et un rôle** :
* S'appelant `EsgiAlM2Lambda{UserName}Tp3Exo1`
* Pouvant être assumé par une Lambda (i.e. par le service `lambda.amazonaws.com`)
* Avec les tags `school = esgi, promotion = al-m2, user = {UserName}`

> Un rôle IAM est une ressource nécessaire avec AWS, c'est ce qui définit les droits d'un service

Terraform contient une commande qui formate proprement le code. **Lancer `terraform fmt`** pour reformater le code

3. **Appliquer le code avec la commande `terraform apply`** et vérifier sur AWS que le rôle a été créé (en allant dans le service IAM). Observer alors qu'un fichier `terraform.tfstate` a été créé (inclure ce fichier dans les commits).
4. Pour créer une Lambda, il faut créer une _archive zip_. **Créer un fichier `app.py` avec le contenu suivant**
```python
def handler(event, context):
    return {"message": "It works!"}
```
**Créer une archive zip qui contient uniquement ce fichier**

5. À partir de la documentation de la ressource [aws_lambda_function](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/lambda_function), **créer une lambda dans un fichier `lambda.tf`** avec :
* Nom : `EsgiAlM2{UserName}Tp3Exo1`
* Rôle : L'_arn_ du rôle créé précédemment (en le récupérant directement depuis l'autre ressource déjà créée)
* Handler : `app.handler`
* Tags `school = esgi, promotion = al-m2, user = {UserName}`
* Runtime : `python3.13`
* L'archive zip construite juste avant comme code source

> On peut même se passer de créer une archive directement en utilisant la _data_ `archive_file`. Des exemples sont disponibles dans la documentation de la ressource `aws_lambda_function`

**Lancer un `terraform apply` et vérifier que la lambda existe sur AWS**

6. Avec le provider AWS, on peut facilement définir des tags par défaut qui seront appliqués à toutes les ressources. **Ajouter les tags habituels en tags par défaut du provider [(voir la doc)](https://registry.terraform.io/providers/hashicorp/aws/latest/docs#default_tags-configuration-block). Supprimer les blocs `tags` de la lambda et du rôle IAM. Lancer `terraform plan` puis `terraform apply` et vérifier que rien ne change sur AWS.**
Le plan va afficher une différence en annonçant la suppression des tags, mais si on vérifie sur AWS ils sont toujours là. **Dans `tp3/reponses/reponses.txt`, expliquer pourquoi** (indice : comparer les attributs `tags` et `tags_all` dans le plan).

7. On souhaite passer la lambda en Python 3.14. **Modifier le runtime et lancer un apply**. On observe alors que Terraform gère naturellement la modification (pas besoin de créer un code spécifique pour créer vs modifier, contrairement au TP2).

**Partie A terminée - Aller voir l'enseignant à son bureau après avoir bien push votre code pour obtenir la suite**
