\# BankGuard – Cloud-Based Banking Transaction Monitoring System



\## Project Overview

BankGuard is a cloud-based banking transaction monitoring prototype developed using Python Flask and AWS services. It monitors simulated banking transactions and identifies high-value transactions using a simple rule-based approach.



\## Features

\- Customer transaction submission

\- Automatic transaction status checking

\- High-value transaction flagging

\- Admin dashboard

\- Transaction search by customer name or account number

\- Transaction history stored in MySQL

\- Security alerts for flagged transactions



\## Transaction Monitoring Rule

\- Amount less than or equal to ₹10,000: Normal

\- Amount greater than ₹10,000: Flagged



\*This is an educational rule-based prototype, not a production fraud detection system.\*



\## Technologies Used



\### Application

\- Python

\- Flask

\- HTML

\- CSS

\- Gunicorn



\### AWS Cloud Services

\- Amazon EC2 – Application hosting

\- Amazon RDS (MySQL) – Database storage

\- Amazon VPC – Network isolation

\- Public and private subnets

\- Internet Gateway

\- Security Groups

\- AWS KMS encryption



\### Development Tools

\- Git

\- GitHub

\- Visual Studio Code

\- Windows PowerShell



\## AWS Architecture



1\. Customer accesses the BankGuard application.

2\. Flask application runs on Amazon EC2.

3\. Gunicorn serves the Flask application.

4\. Application connects to private Amazon RDS MySQL.

5\. Transactions are stored in the database.

6\. Admin dashboard retrieves and displays transaction information.



\## Database

Database name: `bankguard`



Table: `transactions`



Main fields:

\- id

\- customer

\- account

\- amount

\- transaction\_type

\- status

\- created\_at



\## Security Configuration

\- RDS database is configured without public access.

\- Database access is restricted using security groups.

\- Database credentials are stored in a protected environment file on EC2.

\- Application runs through Gunicorn and systemd.

\- SSH access is restricted

