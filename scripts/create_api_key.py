import secrets
import sys
sys.path.append(".")
from app.db.supabase import get_db


def create_api_key(name: str) -> str:
    key = f"sk-agent-{secrets.token_urlsafe(32)}"
    db = get_db()
    db.table("api_keys").insert({
        "name": name,
        "key": key,
        "is_active": True
    }).execute()
    print(f"API Key created for '{name}':")
    print(f"  {key}")
    print("Save this key, it won't be shown again.")
    return key


if __name__ == "__main__":
    name = input("Enter API key name (e.g. agent-service): ")
    create_api_key(name)
