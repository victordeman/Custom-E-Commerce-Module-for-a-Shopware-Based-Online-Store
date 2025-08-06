# Setup Guide

## Prerequisites
- PHP 8.1+
- Node.js 16+
- Python 3.9+
- Shopware 6.x
- MySQL or MongoDB

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/victordeman/E-Commerce_Module_for_a_Shopware_Based_Online_Store.git
   ```
2. Install PHP dependencies:
   ```bash
   composer install
   ```
3. Install Node.js dependencies:
   ```bash
   cd src/frontend
   npm install
   ```
4. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Configure the database in `config/database.yml`.
6. Run the Streamlit app:
   ```bash
   cd streamlit
   streamlit run app.py
   ```

## Shopware Integration
- Copy the module to Shopware's custom plugins directory.
- Run `bin/console plugin:install --activate ECommerceModule`.
