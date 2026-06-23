import platform

import requests


print("Hello Docker")
print(f"Python version: {platform.python_version()}")
print(f"Requests version: {requests.__version__}")
