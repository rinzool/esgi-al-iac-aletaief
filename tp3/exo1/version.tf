# Définition des versions et des providers
terraform {
  required_version = "~> 1.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0" # Version majeure la plus à jour : 6.x
    }
  }
}

# Instanciation du provider AWS à Paris
provider "aws" {
  region  = "eu-west-3"
  profile = "esgi" # Profil défini dans ~/.aws/credentials

  # Tags appliqués par défaut à toutes les ressources créées par ce provider
  default_tags {
    tags = {
      school    = "esgi"
      promotion = "al-m2"
      user      = "ALetaief"
    }
  }
}