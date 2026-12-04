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