# Wazuh SOC Chatbot Lab

## Project Overview

This project demonstrates the integration of Wazuh SIEM with a SOC Chatbot to support security alert analysis and incident investigation.

The objective is to make security monitoring easier by allowing users to interact with a chatbot and understand security events detected by Wazuh.

## Project Objectives

- Monitor endpoint security events using Wazuh.
- Collect and analyze security alerts.
- Build a chatbot interface for SOC-related queries.
- Provide explanations of security alerts.
- Assist with incident investigation and response recommendations.

## Technologies Used

| Technology | Purpose |
|---|---|
| Wazuh | SIEM and security monitoring |
| Python | Chatbot development |
| Windows | Endpoint monitoring |
| Linux | Wazuh server environment |
| API | Communication and integration |
| GitHub | Project documentation |

## Architecture

```text
Windows Endpoint
       |
       v
  Wazuh Agent
       |
       v
  Wazuh Manager
       |
       v
  Security Alerts
       |
       v
  SOC Chatbot
       |
       v
Alert Explanation and
Investigation Guidance
```

## Project Modules

1. Wazuh server configuration
2. Wazuh agent integration
3. Security alert collection
4. Chatbot development
5. Alert analysis
6. Incident response recommendations

## Project Screenshots

Screenshots of the Wazuh dashboard, chatbot interface, and alert analysis will be added here.

## Installation

Installation instructions will be documented in the `documentation/installation.md` file.

## Testing

The chatbot will be tested using sample Wazuh security alerts and documented investigation scenarios.

## Disclaimer

This project is developed for educational purposes and authorized cybersecurity lab testing only.

## Author

Cybersecurity Lab Project

