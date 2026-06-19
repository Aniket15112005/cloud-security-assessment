# Cloud Environment Setup

## Project Overview

This project performs a cloud security assessment and hardening exercise across AWS and Microsoft Azure.

---

# AWS Environment

## Resources Created

### EC2 Instance

Name: Security-Lab-EC2

Purpose:
Used as a sample compute resource for security assessment.

### S3 Bucket

Purpose:
Used for storage security assessment.

### IAM Users

- admin-user
- developer-user

### Security Group

- Security-Lab-SG

Configuration:

- SSH Port 22 open to 0.0.0.0/0

---

# Azure Environment

## Subscription

Azure for Students

## Resource Group

SecurityLab-RG

## Storage Account

<your-storage-account-name>

## Network Security Group

SecurityLab-NSG

## Entra ID User

cloud-admin

---

# Resource Inventory

| Cloud | Resource Type | Name |
|---------|---------|---------|
| AWS | EC2 | Security-Lab-EC2 |
| AWS | S3 | <bucket-name> |
| AWS | IAM User | admin-user |
| AWS | IAM User | developer-user |
| AWS | Security Group | Security-Lab-SG |
| Azure | Resource Group | SecurityLab-RG |
| Azure | Storage Account | <storage-name> |
| Azure | Network Security Group | SecurityLab-NSG |
| Azure | User | cloud-admin |
