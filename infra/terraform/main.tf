terraform {
  required_version = ">= 0.12"
}

provider "aws" {
  region = "us-east-1"
  access_key = "AKIAIOSFODNN7EXAMPLE"
  secret_key = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
}

resource "aws_s3_bucket" "labels" {
  bucket = "prod-customer-labels"
  acl    = "public-read"
}
