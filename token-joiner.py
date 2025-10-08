import aiohttp
import asyncio
import os
import random
import time
from colorama import init, Fore, Style

init(autoreset=True)

class DiscordBot:
    def __init__(self, token):
        self.token = token
        self.headers = {
            'Authorization': token,
            'Content-Type': 'application/json',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
        }
    
    async def entrar_servidor(self, convite):
        """Entra em um servidor - VERSÃO CORRIGIDA"""
        # Pega só o código do convite
        if 'discord.gg/' in convite:
            codigo = convite.split('discord.gg/')[-1]
        else:
            codigo = convite
        
        url = f'https://discord.com/api/v9/invites/{codigo}'
        
        # PAYLOAD QUE O DISCORD ESPERA
        payload = {
            "session_id": self.gerar_session_id()
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=self.headers, json=payload) as response:
                    
                    print(f"📡 Status: {response.status}")
                    
                    if response.status == 200:
                        return True, "✅ Entrou no servidor"
                    elif response.status == 400:
                        # Tenta ver qual é o erro específico
                        try:
                            erro = await response.json()
                            return False, f"❌ {erro.get('message', 'Erro 400')}"
                        except:
                            return False, "❌ Convite inválido"
                    else:
                        return False, f"❌ Erro {response.status}"
                        
        except Exception as e:
            return False, f"❌ Falha: {str(e)}"
    
    def gerar_session_id(self):
        """Gera um session_id aleatório"""
        import string
        caracteres = string.ascii_lowercase + string.digits
        return ''.join(random.choice(caracteres) for _ in range(32))

def carregar_servidores():
    """Carrega lista de servidores"""
    try:
        with open('servidores.txt', 'r') as f:
            return [linha.strip() for linha in f if linha.strip()]
    except:
        return []

async def main():
    print(f"{Fore.CYAN}🤖 Bot Discord - Entrar em Servidores")
    print(f"{Fore.CYAN}═" * 40)
    
    # Verificar arquivo
    if not os.path.exists('servidores.txt'):
        print(f"{Fore.YELLOW}📝 Criando servidores.txt...")
        with open('servidores.txt', 'w') as f:
            f.write("https://discord.gg/exemplo1\n")
        print(f"{Fore.GREEN}✅ Arquivo criado! Coloque os convites lá.")
        return
    
    # Pegar token
    token = input(f"{Fore.WHITE}🔑 Token: ").strip()
    if not token:
        return
    
    # Carregar servidores
    servidores = carregar_servidores()
    if not servidores:
        print(f"{Fore.RED}❌ Nenhum servidor na lista")
        return
    
    print(f"{Fore.GREEN}✅ {len(servidores)} servidores carregados")
    
    # Delay entre entradas
    try:
        delay = int(input(f"{Fore.WHITE}⏰ Delay (segundos): ") or "15")
    except:
        delay = 15
    
    # Confirmar
    print(f"\n{Fore.YELLOW}🎯 Vou entrar em {len(servidores)} servidores")
    print(f"{Fore.YELLOW}⏰ Delay: {delay} segundos")
    
    if input(f"{Fore.WHITE}▶️  Iniciar? (s/n): ").lower() != 's':
        return
    
    # Iniciar bot
    bot = DiscordBot(token)
    sucessos = 0
    
    print(f"\n{Fore.CYAN}🚀 Iniciando...{Style.RESET_ALL}")
    
    for i, servidor in enumerate(servidores, 1):
        print(f"\n[{i}/{len(servidores)}] Entrando em: {servidor}")
        
        sucesso, msg = await bot.entrar_servidor(servidor)
        
        if sucesso:
            sucessos += 1
            print(f"{Fore.GREEN}{msg}")
        else:
            print(f"{Fore.RED}{msg}")
        
        # Esperar antes do próximo
        if i < len(servidores):
            print(f"{Fore.YELLOW}⏳ Esperando {delay}s...")
            time.sleep(delay)
    
    print(f"\n{Fore.CYAN}═" * 40)
    print(f"{Fore.GREEN}🎉 Finalizado! {sucessos}/{len(servidores)} sucessos")

if __name__ == "__main__":
    asyncio.run(main())
    input(f"\n{Fore.CYAN}⏹️  Enter para sair...")