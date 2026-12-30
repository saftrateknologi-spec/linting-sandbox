# linting-sandbox

A small Python utilities project with input validation helpers and static analysis configuration.

## Overview

This repo contains utility functions for validating user input in Python applications, along with linting configuration to maintain code quality.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```python
from utils.validators import validate_email, validate_username

if validate_email("user@example.com"):
    print("Valid email")
```
