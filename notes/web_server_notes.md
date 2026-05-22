runned the web serveice (http)with port 80 default on aws server 
NGINX : its the web serveice that runned on server 
HTTP port 80
security groups updated by adding new rule with http web service serveice 
public IP
web server flow
Your Laptop
    ↓
Internet
    ↓
AWS Public IP
    ↓
NAT Mapping
    ↓
EC2 Private IP
    ↓
Linux Interface ens5
   ↓
Security Group (port 80)
   ↓
NGINX Web Server
   ↓
Linux OS