import argparse
import requests
import re
import time
from colorama import Fore, init
from bs4 import BeautifulSoup
init(autoreset=True)


def bannerr():
    print(Fore.CYAN + """
    ==============================================
                 MINI RECON TOOL
   ==============================================
   """)

def parse_arguments():
    parser = argparse.ArgumentParser(description="Mini HTTP Recon Tool")
    parser.add_argument("target", help="Target URL (ex: http://example.com)")
    return parser.parse_args()

def make_request(url):
    try:
        start = time.time()
        response = requests.get(url, timeout=5)
        print(Fore.GREEN + f"[+] Status Code: {response.status_code}" )
        print(Fore.GREEN + f"[+] Response Size: {len(response.text)} bytes" )
        end = time.time()
        response_time = end - start
        print(Fore.GREEN + f"[+]Time:{response_time} ")
        return response
    except requests.exceptions.RequestsException as e:
        print(Fore.RED + f"[!] Request Error: {e}")
        return None


def normalize_url(url):
    if not url.startswith("http://") and not url.startswith ("https://"):
        url = "http://"+ url
        return url


def extract_title(html):
    match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE)
    if match:
        return match.group(1)
    return "No title found"

def detect_server(headers):
    if "Server" in headers:
        server = headers["Server"]
        print(Fore.CYAN + f"[+]Server detected {server} ")
    else:
        print(Fore.RED + "[-] Server header not found")


def extract_links(html):
    soup = BeautifulSoup(html, "html.parser")
    links = soup.find_all("a")
    print(Fore.YELLOW+ f"\n [+] Links encontrados:{len(links)}")
    for link in links:
        href = link.get("href")
        if href:
            print(Fore.CYAN+href)


def extract_forms(html):
    soup = BeautifulSoup(html, "html.parser")
    forms = soup.find_all("form")
    print(Fore.YELLOW+ f"Forms encontrados:{len(forms)}")
    for form in forms:
        action = form.get("action")
        method = form.get("method")
        print(Fore.MAGENTA+"[+] Forms Encontrados:")
        print(Fore.CYAN+"\n------Form------")
        print(Fore.CYAN+"Method"+method)
        print(Fore.CYAN+"Action:"+ action)
        inputs = form.find_all("input")
        for inp in inputs:
            name = inp.get("name")
            print(Fore.CYAN+"Input"+ name)

def main():
    bannerr()
    args = parse_arguments()

    target = normalize_url(args.target)
    print(Fore.YELLOW + f"[+] Target: {target}")

    response = make_request(target)
    detect_server(response.headers)
    
    if response:
        extract_forms(response.text)
        extract_links(response.text)
        print(Fore.CYAN + "\n[+] Headers: ")
        for key, value in response.headers.items():
            print(f"{key}: {value}")
        title = extract_title(response.text)
        print(Fore.MAGENTA + f"\n[+] Page Title: {title}")



if __name__ == "__main__":
    main()
print(Fore.BLUE+ "=" * 40)
print(Fore.BLUE+ "Author: Gustavo Pedroso")
print(Fore.BLUE+ "=" * 40)

























