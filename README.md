# Dual-Stack CE Config Generator (Sanitized)

Offline network automation portfolio tool that validates site inventory data and renders dual-stack (IPv4/IPv6) Customer Edge (CE) provisioning snippets using Python, YAML, and Jinja2.

## Project Structure

net-dualstack-gen/
├── data/
│   └── sites.yaml
├── templates/
│   └── dualstack_ce.j2
├── out/
├── validate.py
├── generate.py
└── .gitignore

## Guardrails & Engineering Choices
- Pre-render validation (validate.py): Uses Python's ipaddress module and ASN range checks to block invalid IPv4/IPv6 addresses, prefixes, or ASNs before writing configs.
- Strict templating (generate.py): Enables Jinja2 StrictUndefined so missing template variables fail loudly instead of producing silent blanks.
- Sanitization: Uses documentation/private ranges (192.0.2.0/24, 198.51.100.0/24, 2001:db8::/32, private ASNs) and ignores out/ and *.secret.yaml.

## Usage

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install jinja2 pyyaml
python generate.py
