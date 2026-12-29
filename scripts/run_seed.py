"""Wrapper to run seed_database.py with a socket timeout so NLTK downloads don't hang."""
import socket
socket.setdefaulttimeout(5)

from seed_database import main
main()
