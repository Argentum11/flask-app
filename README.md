

```bash
python app.py
```

## Web security

### Client-side session

Create a secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Set the environment variable:

```bash
export SECRET_KEY="<paste generated key>"
```