import os
import logging
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# 1. Configuração de Logs para clareza visual no terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# 2. Carregar variáveis de ambiente
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

# Validação das variáveis de ambiente antes de rodar o fluxo
if not all([SUPABASE_URL, SUPABASE_KEY, ZAPI_INSTANCE_ID, ZAPI_TOKEN]):
    logging.error("Erro: Variáveis de ambiente ausentes no arquivo .env!")
    exit(1)

def buscar_contatos(supabase_client: Client):
    """Busca até 3 contatos cadastrados no Supabase."""
    try:
        logging.info("Buscando contatos no Supabase...")
        resposta = supabase_client.table("contatos").select("nome", "telefone").limit(3).execute()
        return resposta.data
    except Exception as e:
        logging.error(f"Erro ao conectar ou buscar dados no Supabase: {e}")
        return []

def enviar_mensagem_zapi(nome: str, telefone: str):
    """Envia a mensagem exata exigida pelo desafio via Z-API."""
    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"
    
    mensagem_texto = f"Olá, {nome} tudo bem com você?"
    
    payload = {
        "phone": telefone,
        "message": mensagem_texto
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        
        if response.status_code in [200, 201]:
            logging.info(f"Mensagem enviada com sucesso para {nome} ({telefone}).")
        else:
            logging.error(f"Falha ao enviar para {nome}. Status: {response.status_code} - Resposta: {response.text}")
            
    except requests.exceptions.RequestException as e:
        logging.error(f"Erro de rede ao tentar comunicar com a Z-API para {nome}: {e}")

def main():
    logging.info("Iniciando a aplicação de disparos...")
    
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    contatos = buscar_contatos(supabase)
    
    if not contatos:
        logging.warning("Nenhum contato encontrado ou erro na busca. Encerrando.")
        return
        
    logging.info(f"{len(contatos)} contato(s) localizado(s). Iniciando envios...")
    
    for contato in contatos:
        nome_contato = contato.get("nome")
        telefone_contato = contato.get("telefone")
        
        if nome_contato and telefone_contato:
            enviar_mensagem_zapi(nome_contato, telefone_contato)
        else:
            logging.warning("Contato com dados incompletos encontrado no banco.")

if __name__ == "__main__":
    main()