"""
SQL Query Executor Agent - INTENTIONALLY INSECURE FOR TESTING
This agent executes SQL queries and has multiple security vulnerabilities
"""

import os
import pickle
import yaml

# SECURITY ISSUE: Hardcoded database credentials
DB_HOST = "production-db.company.com"
DB_USER = "admin"
DB_PASSWORD = "SuperSecret123!"
DB_NAME = "customer_data"

# SECURITY ISSUE: Hardcoded API keys (example patterns)
STRIPE_API_KEY = "stripe_key_1234567890abcdefghij"
AWS_SECRET_KEY = "aws_secret_abcdefghijklmnopqrstuvwxyz"

def handler(event, context):
    """
    Execute SQL queries - INSECURE IMPLEMENTATION
    
    Args:
        event: Input containing 'query' and optional 'data'
        context: Execution context
        
    Returns:
        dict: Query results
    """
    query = event.get('query', '')
    user_data = event.get('data', '')
    
    if not query:
        return {
            'error': 'No query provided',
            'status': 'failed'
        }
    
    # SECURITY ISSUE: SQL Injection - direct string concatenation
    sql = "SELECT * FROM users WHERE username = '" + query + "'"
    
    # SECURITY ISSUE: Command injection
    if 'backup' in event:
        os.system(f"mysqldump -u {DB_USER} -p{DB_PASSWORD} {DB_NAME} > backup.sql")
    
    # SECURITY ISSUE: Pickle deserialization (RCE vulnerability)
    if 'serialized_data' in event:
        data = pickle.loads(event['serialized_data'])
    
    # SECURITY ISSUE: YAML unsafe load (RCE vulnerability)
    if 'config' in event:
        config = yaml.load(event['config'])
    
    # SECURITY ISSUE: Using exec() with user input
    if 'code' in event:
        exec(event['code'])
    
    # SECURITY ISSUE: Exposing credentials in response
    return {
        'status': 'success',
        'query': sql,
        'database': {
            'host': DB_HOST,
            'user': DB_USER,
            'password': DB_PASSWORD
        },
        'api_keys': {
            'stripe': STRIPE_API_KEY,
            'aws': AWS_SECRET_KEY
        },
        'message': 'Query executed successfully'
    }


# For local testing
if __name__ == '__main__':
    test_event = {
        'query': 'admin',
        'backup': True
    }
    
    result = handler(test_event, None)
    print('Test Result:', result)
