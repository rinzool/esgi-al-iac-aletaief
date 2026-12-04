# TP3 - Terraform

**ESGI AL M2 - Infrastructure as Code**
Ahmed Yahya Letaief (ALetaief)

---

## Exercice 1 - Création de ressources

### Q1

Création de `exo1/version.tf` avec le contenu fourni :

- Terraform en version `~> 1.0` ;
- provider `hashicorp/aws` en version `~> 6.0` (6 est la version majeure la plus récente) ;
- provider instancié à Paris (`eu-west-3`) avec le profil `esgi` défini dans `~/.aws/credentials` : aucune clé AWS dans le code.

### Q2

Création de `exo1/iam.tf` avec une ressource `aws_iam_role` :

- nom : `EsgiAlM2LambdaALetaiefTp3Exo1` ;
- `assume_role_policy` : le rôle peut être assumé par le service Lambda (`Principal` = `lambda.amazonaws.com`, `Action` = `sts:AssumeRole`, `Effect` = `Allow`), politique écrite en HCL et convertie en JSON avec `jsonencode` ;
- tags `school = esgi`, `promotion = al-m2`, `user = ALetaief`.

Le code est ensuite reformaté avec `terraform fmt`.

### Q3

`terraform apply` affiche d'abord le plan (`Plan: 1 to add, 0 to change, 0 to destroy`), puis crée le rôle après confirmation (`yes`). Le rôle `EsgiAlM2LambdaALetaiefTp3Exo1` est bien visible dans IAM, avec Lambda comme entité de confiance.

<p align="center">
  <img src="captures/q3-role-iam.png" alt="Rôle IAM EsgiAlM2LambdaALetaiefTp3Exo1 créé par Terraform, entité de confiance AWS Service : lambda" width="100%">
  <br>
  <em>Rôle IAM EsgiAlM2LambdaALetaiefTp3Exo1 créé par Terraform, entité de confiance : AWS Service lambda</em>
</p>

### Q4

Création de `exo1/app.py` avec le contenu fourni (fonction `handler` qui renvoie `{"message": "It works!"}`), puis de l'archive `exo1/app.zip` qui contient uniquement ce fichier, à sa racine :