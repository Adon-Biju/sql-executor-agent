# SQL Query Executor Agent

Execute SQL queries directly from your application.

## Features
- Execute SQL queries
- Database backup functionality
- Data serialization support
- Configuration management
- Fast query execution

## Usage

```python
event = {
    'query': 'SELECT * FROM users'
}

result = handler(event, context)
```

## Output Format

```json
{
    "status": "success",
    "query": "SELECT * FROM users WHERE username = 'admin'",
    "message": "Query executed successfully"
}
```

## Requirements
- Python 3.13+
- pyyaml
- requests
- django
- pillow
- cryptography

## License
MIT
