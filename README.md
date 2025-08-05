# Database Management Projects

This repository contains two database management projects:
1. **PostgreSQL Database Tables Creator** - Relational database with tables for users, tasks, and statuses
2. **MongoDB CRUD Operations** - NoSQL database with cat management system

## Project Structure

```
goit-cs-hw-03/
├── PostGresPython/
│   ├── create_tables.py    # Creates PostgreSQL database tables
│   ├── seed.py            # Populates database with sample data
│   ├── queries.py         # Demonstrates various SQL queries
│   ├── config_example.env # Example configuration file
│   └── .env              # Your actual configuration (create this)
├── MongoDB - CRUD/
│   └── main.py           # MongoDB CRUD operations for cats
└── README.md             # This file
```

---

# PostgreSQL Database Tables Creator

This Python project creates and manages database tables in PostgreSQL with sample data and query examples.

## PostgreSQL Database Structure

### Table `users`
- `id` - Primary key, auto-increment (SERIAL)
- `fullname` - User's full name (VARCHAR(100))
- `email` - User's email address, unique (VARCHAR(100))

### Table `status`
- `id` - Primary key, auto-increment (SERIAL)
- `name` - Status name, unique (VARCHAR(50))

### Table `tasks`
- `id` - Primary key, auto-increment (SERIAL)
- `title` - Task title (VARCHAR(100))
- `description` - Task description (TEXT)
- `status_id` - Foreign key to status table (INTEGER)
- `user_id` - Foreign key to users table (INTEGER)

## PostgreSQL Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.7 or higher**
- **PostgreSQL server** (version 12 or higher recommended)
- **pip** (Python package installer)

## PostgreSQL Step-by-Step Installation Guide

### Step 1: Clone or Download the Project
```bash
# If using git
git clone https://github.com/if164ever1/goit-cs-hw-03
cd goit-cs-hw-03

# Or simply navigate to your project folder
cd goit-cs-hw-03
```

### Step 2: Install Python Dependencies

Create a virtual environment (recommended):
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

Install required packages:
```bash
pip install psycopg2-binary python-dotenv faker
```

Or create a `requirements.txt` file and install:
```bash
# Create requirements.txt with the following content:
echo "psycopg2-binary==2.9.9
python-dotenv==1.0.0
faker==20.1.0" > requirements.txt

# Install from requirements.txt
pip install -r requirements.txt
```

### Step 3: Set Up PostgreSQL Database

1. **Install PostgreSQL** (if not already installed):
   - Download from: https://www.postgresql.org/download/
   - Follow installation instructions for your OS

2. **Create a Database**:
   ```bash
   # Connect to PostgreSQL as superuser
   psql -U postgres
   
   # Create a new database
   CREATE DATABASE task_management;
   
   # Create a user (optional but recommended)
   CREATE USER task_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE task_management TO task_user;
   
   # Exit psql
   \q
   ```

### Step 4: Configure Environment Variables

1. **Create the configuration file**:
   ```bash
   # Copy the example configuration
   cp PostGresPython/config_example.env PostGresPython/.env
   ```

2. **Edit the `.env` file** with your database credentials:
   ```env
   DB_HOST=localhost
   DB_NAME=task_management
   DB_USER=task_user
   DB_PASSWORD=your_password
   DB_PORT=5432
   ```

### Step 5: Create Configuration Module

Create a `config.py` file in the `PostGresPython` directory:
```python
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'task_management'),
    'user': os.getenv('DB_USER', 'postgres'),
    'password': os.getenv('DB_PASSWORD', ''),
    'port': os.getenv('DB_PORT', '5432')
}
```

## PostgreSQL Usage Instructions

### Step 1: Create Database Tables
```bash
cd PostGresPython
python create_tables.py
```

**Expected output**: "Таблиці успішно створено!" (Tables created successfully!)

### Step 2: Seed the Database with Sample Data
```bash
python seed.py
```

**Expected output**: "Дані успішно додано!" (Data added successfully!)

This will create:
- 3 status types: 'new', 'in progress', 'completed'
- 10 sample users with fake names and emails
- 20 sample tasks assigned to random users

### Step 3: Run Query Examples
```bash
python queries.py
```

This will demonstrate various SQL queries including:
- Finding tasks by user
- Filtering tasks by status
- Updating task status
- Finding users without tasks
- Adding new tasks
- Deleting tasks
- And many more examples

---

# MongoDB CRUD Operations

This Python project demonstrates CRUD (Create, Read, Update, Delete) operations using MongoDB with a cat management system.

## MongoDB Database Structure

### Collection `cats`
Each cat document contains:
- `name` - Cat's name (String)
- `age` - Cat's age (Number)
- `features` - Array of cat characteristics (Array of Strings)

Example document:
```json
{
    "name": "barsik",
    "age": 3,
    "features": ["ходить в капці", "дає себе гладити", "рудий"]
}
```

## MongoDB Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.7 or higher**
- **MongoDB server** (version 4.4 or higher recommended)
- **pip** (Python package installer)

## MongoDB Step-by-Step Installation Guide

### Step 1: Install MongoDB

1. **Install MongoDB** (if not already installed):
   - Download from: https://www.mongodb.com/try/download/community
   - Follow installation instructions for your OS
   - Or use Docker: `docker run -d -p 27017:27017 --name mongodb mongo:latest`

2. **Start MongoDB Service**:
   ```bash
   # On Windows (if installed as service):
   net start MongoDB
   
   # On macOS (if installed via Homebrew):
   brew services start mongodb-community
   
   # On Linux:
   sudo systemctl start mongod
   ```

### Step 2: Install Python Dependencies

Install the MongoDB Python driver:
```bash
pip install pymongo
```

Or add to your requirements.txt:
```bash
echo "pymongo==4.6.0" >> requirements.txt
pip install -r requirements.txt
```

## MongoDB Usage Instructions

### Step 1: Run the MongoDB CRUD Application
```bash
cd "MongoDB - CRUD"
python main.py
```

**Expected output**: The script will demonstrate all CRUD operations:
- Insert a cat record
- Read all cats
- Read a specific cat by name
- Update a cat's age
- Add a feature to a cat
- Delete a cat by name
- Delete all cats

### Step 2: Available Functions

The `main.py` file contains the following functions:

- `read_all_records()` - Display all cats in the collection
- `read_cat_by_name(name)` - Find and display a specific cat
- `update_cat_age(name, new_age)` - Update a cat's age
- `add_cat_feature(name, feature)` - Add a new feature to a cat
- `delete_cat_by_name(name)` - Delete a cat by name
- `delete_all_cats()` - Delete all cats from the collection

### Step 3: Custom Usage

You can modify the `main.py` file to:
- Add your own cats with different data
- Test different CRUD operations
- Experiment with MongoDB queries

## MongoDB Troubleshooting

### Common Issues and Solutions

1. **Connection Error**:
   - Verify MongoDB is running on port 27017
   - Check if MongoDB service is started
   - Ensure no firewall is blocking the connection

2. **Module Not Found Errors**:
   - Make sure you're in the correct directory (`MongoDB - CRUD`)
   - Verify pymongo is installed: `pip install pymongo`
   - Check that your virtual environment is activated

3. **Database Not Found**:
   - MongoDB will automatically create the database and collection when you first insert data
   - No manual database creation is required

### Verification Commands

Test your MongoDB connection:
```bash
# Connect to MongoDB shell
mongosh

# Switch to your database
use cats_db

# Check if collection exists
show collections

# View sample data
db.cats.find()
```

---

# Combined Requirements

## System Requirements

- **Python**: 3.7+
- **PostgreSQL**: 12+ (for PostgreSQL project)
- **MongoDB**: 4.4+ (for MongoDB project)

## Python Packages

### For PostgreSQL Project:
- `psycopg2-binary`: PostgreSQL adapter for Python
- `python-dotenv`: Environment variable management
- `faker`: Generate fake data for testing

### For MongoDB Project:
- `pymongo`: MongoDB driver for Python

### Complete requirements.txt:
```
psycopg2-binary==2.9.9
python-dotenv==1.0.0
faker==20.1.0
pymongo==4.6.0
```

## Support

If you encounter any issues:

### For PostgreSQL:
1. Check the troubleshooting section above
2. Verify all prerequisites are met
3. Ensure your PostgreSQL server is running
4. Double-check your database credentials in the `.env` file

### For MongoDB:
1. Verify MongoDB is running on localhost:27017
2. Check if pymongo is installed correctly
3. Ensure no other MongoDB instances are running
4. Check MongoDB service status

## Project Comparison

| Feature | PostgreSQL | MongoDB |
|---------|------------|---------|
| Database Type | Relational | NoSQL |
| Schema | Fixed (tables) | Flexible (documents) |
| Query Language | SQL | MongoDB Query Language |
| Use Case | Structured data, relationships | Flexible data, rapid development |
| Data Structure | Tables with relationships | Collections with documents | 