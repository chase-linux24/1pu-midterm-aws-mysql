# 1PU Mid-Term: AWS MySQL Deployment with EC2, RDS & Python

## Overview
Deployed a secure cloud environment on AWS to host a MySQL database using EC2 and RDS.
Configured networking (VPC, Subnets, IGW, NACL, Security Groups), provisioned infrastructure,
and wrote a Python script to connect to the database and display full schema and data.

## Architecture
- **VPC**: 1pu-vpc (10.0.0.0/16) with public subnet, Internet Gateway, and Route Table
- **EC2**: Ubuntu 22.04 t2.micro — application/client tier
- **RDS**: MySQL 8.0 db.t3.micro — managed database tier
- **Security**: NACLs + Security Groups restricting traffic to required ports only

## AWS Services Used
| Service | Purpose |
|---------|---------|
| IAM | Created scoped users for each team role (least privilege) |
| VPC | Isolated private network for all resources |
| EC2 | Ubuntu instance — MySQL client and Python runtime |
| RDS | Managed MySQL 8.0 database instance |
| Security Groups | Instance-level firewall (ports 22, 80, 443, 3306) |
| Network ACL | Subnet-level stateless firewall |

## Database
- **Database**: pu1_database
- **Tables**: students, aws_basics, linux_commands
- **Engine**: MySQL 8.4.8

## Python Script
`db_schema.py` connects to RDS and displays:
- All tables in the database
- Full schema (fields, types, constraints) for each table
- All data rows from each table

## Setup
### Prerequisites
- AWS Account with IAM admin access
- EC2 instance with MySQL client installed
- RDS MySQL instance in same VPC

### Install Python connector
```bash
pip3 install mysql-connector-python --break-system-packages
```

### Run the script
```bash
python3 db_schema.py
```

## Skills Demonstrated
- AWS VPC networking and security configuration
- EC2 provisioning and Linux administration
- RDS MySQL deployment and management
- Python database programming
- IAM user and policy management
- Infrastructure security best practices

## Certification
RHCSA Certified | Yellowtail Tech Bootcamp | May 2026
