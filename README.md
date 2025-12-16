<<<<<<< HEAD
# Network Scanner CLI

![Tests](https://github.com/YOUR_USERNAME/is4010-final-network-scanner/actions/workflows/tests.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)

A professional command-line network scanner built with Python, Typer, and Scapy.

## Features

- Discovers active devices on the network using ARP requests.
- Displays the IP and MAC addresses of discovered devices.
- Command-line interface for easy use.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your_username/is4010-final-network-scanner.git
   cd is4010-final-network-scanner
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python src/main.py -t <TARGET_IP_RANGE>
```

Example:
```bash
python src/main.py -t 192.168.1.1/24
```

## Development

To run the tests, use pytest:
```bash
pytest
```

## CI/CD

This project uses GitHub Actions for continuous integration. The workflow is defined in `.github/workflows/tests.yml`. It automatically runs the tests on every push and pull request to the `main` branch.

## AI Agent Documentation

The `AGENTS.md` file documents the usage of AI agents in the development of this project.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
=======
# is4010-final-networkscanner
Scans your home WI-FI network to find all connected devices
>>>>>>> 49792d564b6dfd7ec6346549b04a4241ef9d970d
