#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import logging
import os
import sys

logger = logging.getLogger(__name__)


def main() -> None:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.environments.local")
    if os.getenv("DJANGO_SETTINGS_MODULE") == "config.environments.local":
        try:
            import dotenv
        except ModuleNotFoundError:
            logger.error("Make sure python-dotenv is installed")
            raise

        dotenv.load_dotenv(".env.local")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    # If we're running a Django shell, set DJANGO_READ_ONLY env var default to true.
    # Writes can be enabled from within shell via django_read_only.enable_writes()
    if len(sys.argv) > 1 and sys.argv[1] == "shell_plus":
        os.environ.setdefault("DJANGO_READ_ONLY", "1")

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()