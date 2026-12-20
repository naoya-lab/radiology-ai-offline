"""Compatibility entry point."""
from app.core import answer
from app.memory import save
from app.models.ollama import NoRedirect, require_installed_model
from app.main import main

if __name__ == '__main__':
    main()
