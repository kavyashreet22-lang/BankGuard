# BankGuard – Cloud-Based Banking Transaction Monitoring System

## Project Overview

BankGuard is a cloud-hosted banking transaction monitoring web application developed using Python Flask and MySQL.

The application allows customers to register, log in, and submit transactions. It automatically classifies transactions based on a predefined amount threshold. Administrators can monitor transactions, identify flagged transactions, view customer information, and review security alerts.

The application is deployed on Amazon Web Services (AWS), using multiple EC2 instances behind an Application Load Balancer to demonstrate application-layer high availability.

## Project Objectives

- Develop a simple banking transaction monitoring application.
- Implement customer and administrator authentication.
- Monitor transactions and identify potentially suspicious amounts.
- Deploy the application using AWS cloud infrastructure.
- Demonstrate application-layer high availability using multiple EC2 instances.
- Secure database storage using AWS KMS encryption.
- Monitor application performance and collect logs using Amazon CloudWatch.

## Technologies Used

### Programming and Application
- Python
- Flask
- HTML
- CSS
- PyMySQL
- Gunicorn

### Database
- Amazon RDS
- MySQL

### AWS Services
- Amazon EC2
- Amazon VPC
- Application Load Balancer (ALB)
- Amazon RDS
- AWS Key Management Service (KMS)
- Amazon CloudWatch
- AWS Identity and Access Management (IAM)
- Internet Gateway
- Security Groups

### Version Control
- Git
- GitHub

## Application Features

### Customer Module
- Customer registration.
- Secure login and logout.
- Customer dashboard.
- Transaction submission.
- Transaction status display.
- View transaction information.

### Administrator Module
- Administrator login.
- Admin dashboard.
- Monitor all transactions.
- Search transactions.
- View flagged transactions.
- View customer information.
- Review security alerts.
- View transaction statistics.

### Transaction Monitoring

BankGuard uses a predefined transaction amount threshold:

- Transactions up to ₹10,000 are classified as Normal.
- Transactions above ₹10,000 are classified as Flagged.

This is a demonstration rule for the academic project and is not a real banking fraud detection system.

## AWS Cloud Architecture

The application is deployed in the AWS Mumbai Region (ap-south-1).

### 1. Amazon VPC
A dedicated VPC named `BankGuard-VPC` was created to provide network isolation.

The VPC contains four subnets:

- BankGuard-Public-A – ap-south-1a
- BankGuard-Public-B – ap-south-1b
- BankGuard-Private-A – ap-south-1a
- BankGuard-Private-B – ap-south-1b

An Internet Gateway provides internet connectivity to the public subnets.

### 2. Amazon EC2

Two Amazon Linux 2023 EC2 instances host the BankGuard application:

- BankGuard-EC2-A – ap-south-1a
- BankGuard-EC2-B – ap-south-1b

Both instances run the Flask application using Gunicorn and systemd.

### 3. Application Load Balancer

An internet-facing Application Load Balancer distributes incoming HTTP requests across the two EC2 instances.

The target group uses the `/login` health check endpoint to monitor application availability.

This provides application-layer redundancy across two Availability Zones.

### 4. Amazon RDS

Amazon RDS for MySQL is used to store application data.

Database details:
- DB identifier: `bankguard-db1`
- Engine: MySQL
- Database: `bankguard`
- Storage: 20 GiB
- Public access: Disabled

The RDS database is configured in a private network and accepts database connections through the configured EC2 security group.

**Note:** The current RDS deployment uses a single Availability Zone. Therefore, the application layer demonstrates high availability, but the complete application and database architecture is not fully multi-AZ highly available.

### 5. AWS KMS Encryption

Amazon RDS storage encryption is enabled using the AWS-managed KMS key:

`aws/rds`

This protects the database storage through encryption at rest.

### 6. Amazon CloudWatch Monitoring and Logging

Amazon CloudWatch is configured to monitor both EC2 instances and collect BankGuard logs.

#### EC2 CPU Monitoring

Two CloudWatch CPU alarms were created:

- `BankGuard-EC2-A-CPU-High`
- `BankGuard-EC2-B-CPU-High`

Monitoring configuration:
- Metric: CPUUtilization
- Statistic: Average
- Period: 5 minutes
- Threshold: Greater than 80%
- Evaluation: 1 datapoint

#### Application Logs

CloudWatch collects
