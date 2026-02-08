from src.config.settings import settings

print(f"Database URL: {settings.database_url}")
print(f"Driver type: {settings.database_url.split(':')[0]}")