# TP3 - Terraform

**ESGI AL M2 - Infrastructure as Code**
Ahmed Yahya Letaief (ALetaief)

---

## Exercice 1 - Création de ressources

### Q1

Création de `exo1/version.tf` avec le contenu fourni :

- Terraform en version `~> 1.0` ;
- provider `hashicorp/aws` en version `~> 6.0` (6 est la version majeure la plus récente) ;
- provider instancié à Paris (`eu-west-3`) avec le profil `esgi` défini dans `~/.aws/credentials`.

### Q2

Création de `exo1/iam.tf` avec une ressource `aws_iam_role` :

- nom : `EsgiAlM2LambdaALetaiefTp3Exo1` ;
- `assume_role_policy` : le rôle peut être assumé par le service Lambda (`Principal` = `lambda.amazonaws.com`, `Action` = `sts:AssumeRole`, `Effect` = `Allow`), politique écrite en HCL et convertie en JSON avec `jsonencode` ;
- tags `school = esgi`, `promotion = al-m2`, `user = ALetaief`.

Le code est ensuite reformaté avec `terraform fmt`.