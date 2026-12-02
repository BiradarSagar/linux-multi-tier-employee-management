# Linux Multi-Tier Employee Management System

A Linux server administration and deployment project demonstrating how to deploy and manage a Python Flask web application using Rocky Linux, MariaDB, Gunicorn and Nginx.

## Project Overview

This project implements an Employee Management System on a Rocky Linux server. It demonstrates Linux administration, application deployment, database management, reverse proxy configuration, service management, security practices, logging, monitoring and backup recovery.

## Architecture

```text
                 Client Browser
                       |
                       | HTTP :80
                       v
                  NGINX Server
                       |
                       | Reverse Proxy
                       v
               Gunicorn :8000
                 (127.0.0.1)
                       |
                       v
                 Flask Application
                       |
                       | Database Connection
                       v
                 MariaDB :3306
                 (127.0.0.1)
                       |
                       v
                employee_management
```

## Technology Stack

| Category | Technologies |
|---|---|
| Operating System | Rocky Linux 9 |
| Backend | Python, Flask |
| Application Server | Gunicorn |
| Web Server | Nginx |
| Database | MariaDB |
| Python Libraries | PyMySQL, python-dotenv, Flask-WTF |
| Service Management | systemd |
| Security | SELinux, firewalld, SSH keys, Linux permissions and ACL |
| Monitoring | top, free, df, journalctl |
| Backup | mariadb-dump, tar, gzip, logrotate |
| Version Control | Git |

## Features

- Employee dashboard
- Add employee records
- Edit employee records
- Delete employee records
- Search employee records
- MariaDB database integration
- Nginx reverse proxy
- Gunicorn application server
- systemd service management
- Linux users, groups and permissions
- Backup and database recovery
- Application and server log management

## Project Directory Structure

```text
linux-multi-tier-webapp/
|
|-- application/
|   |-- app.py
|   |-- database.py
|   |-- requirements.txt
|   |-- templates/
|   |-- static/
|   |   |-- css/
|   |   |-- js/
|
|-- nginx/
|-- database/
|-- scripts/
|-- logs/
|-- backups/
|-- config/
|-- docs/
|-- permission-lab/
|-- .gitignore
|-- README.md
```

## Deployment Environment

- Operating System: Rocky Linux 9
- Nginx listens on port 80.
- Gunicorn listens on 127.0.0.1:8000.
- MariaDB listens on 127.0.0.1:3306.
- Flask application runs through Gunicorn.
- systemd manages the application service.

## Installation and Deployment

### 1. Install system packages

```bash
sudo dnf install nginx mariadb-server python3 python3-pip git -y
```

### 2. Create Python virtual environment

```bash
cd /opt/linux-multi-tier-webapp/application

python3 -m venv ../.venv

../.venv/bin/pip install -r requirements.txt
```

### 3. Configure environment variables

Create an `.env` file inside the application directory.

Configure the database connection and Flask secret key using your own secure values.

Never commit `.env` to GitHub.

### 4. Configure MariaDB

Create the application database and a dedicated database user.

Import or create the required `employees` table and configure the application database credentials.

### 5. Configure Gunicorn

Gunicorn runs the Flask application using:

```bash
gunicorn --workers 3 --bind 127.0.0.1:8000 app:app
```

### 6. Configure Nginx

Nginx acts as a reverse proxy and forwards incoming HTTP requests to Gunicorn.

Configuration file:

```text
/etc/nginx/conf.d/employee-management.conf
```

Validate and restart Nginx:

```bash
sudo nginx -t
sudo systemctl restart nginx
```

### 7. Configure systemd

The application is managed through:

```text
/etc/systemd/system/employee-management.service
```

Manage the service:

```bash
sudo systemctl start employee-management
sudo systemctl stop employee-management
sudo systemctl restart employee-management
sudo systemctl status employee-management
```

### 8. Access the application

Open the server IP address in a browser:

```text
http://YOUR_SERVER_IP
```

## Linux Security and Administration

This project includes practical Linux administration tasks:

- User and group management
- File ownership and permissions
- ACL configuration
- SUID and SGID permission labs
- LVM and filesystem management
- SSH key-based authentication
- Root SSH login disabled
- Firewalld configuration
- SELinux enforcing mode
- MariaDB local-only network binding
- Restricted database privileges
- Dedicated application service account

## Logging and Monitoring

Application logs:

```text
/opt/linux-multi-tier-webapp/logs/
```

Nginx logs:

```text
/var/log/nginx/access.log
/var/log/nginx/error.log
```

Useful commands:

```bash
top
free -h
df -h
sudo journalctl -u employee-management
sudo journalctl -u nginx
```

Log rotation is configured through:

```text
/etc/logrotate.d/employee-management
```

## Backup and Recovery

Database backup:

```bash
sudo mariadb-dump employee_management | gzip > employee_backup.sql.gz
```

Application backup:

```bash
sudo tar -czf application_backup.tar.gz application/
```

Database recovery:

```bash
sudo mariadb employee_management < employee_backup.sql
```

For compressed backups, decompress the file before importing.

## Troubleshooting

Check application service:

```bash
sudo systemctl status employee-management
```

Check Nginx:

```bash
sudo systemctl status nginx
```

Check MariaDB:

```bash
sudo systemctl status mariadb
```

Check listening ports:

```bash
sudo ss -tulnp
```

Test application backend:

```bash
curl -I http://127.0.0.1:8000/
```

Test Nginx:

```bash
curl -I http://127.0.0.1/
```

Check Nginx configuration:

```bash
sudo nginx -t
```

## Learning Outcomes

Through this project, I practised:

- Linux server administration
- Linux storage and permissions
- Database installation and management
- Flask application deployment
- Gunicorn configuration
- Nginx reverse proxy configuration
- systemd service management
- Linux security hardening
- Logs and resource monitoring
- Backup and recovery
- Production-style troubleshooting
- Git version control

## Author

**Sagar Biradar**

Aspiring Cloud & DevOps Engineer

GitHub: https://github.com/BiradarSagar

---
## 📸 Project Screenshots

### Employee Dashboard
![Employee Dashboard](screenshots/dashboard.png.png)

### Add Employee
![Add Employee](screenshots/add-employee.png.png)

### Edit Employee
![Edit Employee](screenshots/edit-employee.png.png)
