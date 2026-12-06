import os
with open("ip_list.txt","r") as file:
    with open("ping_results.txt", "w") as output_file:
          for ip in file:
             print(ip.strip())
             result = os.system(f"ping -n 1 {ip.strip()} > NUL 2>&1")
             if result == 0:
              print("Success")
             else:
              print("Failed")

                   

        