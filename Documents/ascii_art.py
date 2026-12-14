import pyfiglet
from colorama import Fore, Style, init

init(autoreset=True)

text = input("Skriv ditt namn: ")

ascii_text = pyfiglet.figlet_format(text)

print(Fore.CYAN + ascii_text)
print(Fore.YELLOW + "Welcome to Cybersecurity!")