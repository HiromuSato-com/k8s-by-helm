terraform {
  required_version = ">= 1.9.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    tls = {
      source  = "hashicorp/tls"
      version = "~> 4.0"
    }
  }

  # S3バックエンドの設定
  # terraform init 前に terraform.tfvars の値を参照して書き換えてください
  # または: terraform init -backend-config="bucket=<YOUR_BUCKET>" -backend-config="dynamodb_table=<YOUR_TABLE>"
  backend "s3" {
    key     = "level-1/terraform.tfstate"
    region  = "ap-northeast-1"
    encrypt = true
    # bucket         = "<YOUR_STATE_BUCKET>"    # terraform init 時に指定
    # dynamodb_table = "<YOUR_LOCK_TABLE>"       # terraform init 時に指定
  }
}

provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = var.cluster_name
      Environment = var.environment
      ManagedBy   = "terraform"
    }
  }
}

# ----------------------------------------
# Stage 1: ECR (先行適用: terraform apply -target=module.ecr)
# ----------------------------------------
module "ecr" {
  source       = "./modules/ecr"
  cluster_name = var.cluster_name
}

# ----------------------------------------
# Stage 2: VPC + EKS + IAM (フル適用: terraform apply)
# ----------------------------------------
module "vpc" {
  source       = "./modules/vpc"
  cluster_name = var.cluster_name
  aws_region   = var.aws_region
}

module "eks" {
  source             = "./modules/eks"
  cluster_name       = var.cluster_name
  cluster_version    = var.kubernetes_version
  vpc_id             = module.vpc.vpc_id
  private_subnet_ids = module.vpc.private_subnet_ids
  public_subnet_ids  = module.vpc.public_subnet_ids
  node_instance_type = var.node_instance_type
  node_desired_size  = var.node_desired_size
  node_min_size      = var.node_min_size
  node_max_size      = var.node_max_size
}

# IAM は EKS の OIDC Provider URL が必要なため、EKS 作成後に適用される
module "iam" {
  source                    = "./modules/iam"
  cluster_name              = var.cluster_name
  cluster_oidc_issuer_url   = module.eks.cluster_oidc_issuer_url
  cluster_oidc_provider_arn = module.eks.cluster_oidc_provider_arn

  depends_on = [module.eks]
}
