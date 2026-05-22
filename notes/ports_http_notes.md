# Ports and HTTP/HTTPS Notes

## What is a Port?
A port identifies a specific service running on a system.

IP address identifies the device.
Port identifies the service.

Example:
192.168.1.5:80

---

## Common Ports

| Port | Service |
|------|----------|
| 20/21 | FTP |
| 22 | SSH |
| 53 | DNS |
| 80 | HTTP |
| 443 | HTTPS |

---

## What is HTTP?
HTTP (HyperText Transfer Protocol) is used for web communication.

HTTP is NOT encrypted.

---

## What is HTTPS?
HTTPS is secure HTTP using TLS encryption.

HTTPS protects:
- passwords
- cookies
- sensitive data

---

## Browser Communication Flow
1. user enters website
2. DNS resolves domain
3. TCP connection established
4. HTTP/HTTPS request sent
5. server responds

---

## Why Ports Matter in Cybersecurity
Attackers scan ports to identify:
- running services
- exposed systems
- vulnerabilities