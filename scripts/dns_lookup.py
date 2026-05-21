import socket 
website= input("Enter the website domain name:")
website_ip = socket.gethostbyname(website)
print(f"IP Address of {website}: {website_ip}")
