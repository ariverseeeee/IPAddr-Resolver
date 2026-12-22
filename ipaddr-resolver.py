import socket

while True:
    
    print("=====SOCKET BASICS=====")
    hostname = input("Enter hostname (press 0 to exit): ")

    try:
        
        if hostname == "0":
            print("Exiting socket program...")
            break
            
        else:
            ipaddr = socket.gethostbyname(hostname)
            
    except socket.gaierror:
        
        print("Unable to resolve hostname")

    else:

        print("Resolved Ipv4: ", ipaddr)
        choice = input("Do you want to save result to a file (Y / N)? ")
        
        if choice.upper() == "Y":
            
            with open("ipaddr.txt", "a") as file:
                
                file.write(f"Hostname: {hostname} \nIP Address: {ipaddr}\n\n")
                
        elif choice.lower == "N":
            
            print("As you wish.......")
            
        else:
            
            print("Invalid Choice!")
