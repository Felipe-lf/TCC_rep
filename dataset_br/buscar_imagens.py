import os
import requests
import time
import sys
import re



API_KEY = "" 

ARQUIVO_COORDENADAS = "coordenadas.txt"

PASTA_SAIDA = "dataset_imagens_br"

ZOOM = 20
LARGURA = 640
ALTURA = 640

DELAY_ENTRE_REQUISICOES = 1

def encontrar_indice_inicial(pasta):
    """Verifica a pasta e encontra o maior número de arquivo para continuar a sequência."""
    if not os.path.exists(pasta):
        print(f"Pasta '{pasta}' não encontrada. Ela será criada e a contagem começará do 1.")
        return 1
    
    max_num = 0
    padrao = re.compile(r"^\d+\.(jpg|jpeg|png)$", re.IGNORECASE)
    
    arquivos_encontrados = os.listdir(pasta)
    if not arquivos_encontrados:
        print("Pasta de saída está vazia. Começando a contagem do 1.")
        return 1

    for nome_arquivo in arquivos_encontrados:
        if padrao.match(nome_arquivo):
            try:
                num_arquivo = int(os.path.splitext(nome_arquivo)[0])
                if num_arquivo > max_num:
                    max_num = num_arquivo
            except ValueError:
                continue
                
    print(f"Última imagem encontrada na pasta: {max_num:04d}.jpg. A nova contagem começará a partir do próximo número.")
    return max_num + 1

def main():
    """Função principal para baixar e adicionar imagens de forma incremental."""
    print("--- Script para Download Incremental de Imagens por Coordenadas ---")

    if API_KEY == "SUA_CHAVE_API_AQUI" or not API_KEY:
        print("\nERRO: Por favor, configure sua chave de API na variável 'API_KEY'.")
        sys.exit(1)

    os.makedirs(PASTA_SAIDA, exist_ok=True)
    print(f"Imagens serão salvas na pasta: '{PASTA_SAIDA}/'")

    try:
        with open(ARQUIVO_COORDENADAS, 'r', encoding='utf-8') as f:
            coordenadas_lista = [line.strip() for line in f if line.strip()]
        if not coordenadas_lista:
            print(f"\nERRO: O arquivo '{ARQUIVO_COORDENADAS}' está vazio.")
            sys.exit(1)
        print(f"Encontradas {len(coordenadas_lista)} novas coordenadas para baixar.")
    except FileNotFoundError:
        print(f"\nERRO: Arquivo '{ARQUIVO_COORDENADAS}' não encontrado.")
        sys.exit(1)

    indice_inicial = encontrar_indice_inicial(PASTA_SAIDA)

    print(f"\nIniciando o processo de download a partir do índice {indice_inicial}...")
    
    for i, linha_coord in enumerate(coordenadas_lista, start=indice_inicial):
        print(f"Processando coordenada: {linha_coord} (Salvará como imagem {i:04d}.jpg)")
        
        try:
            lat, lon = map(float, [s.strip() for s in linha_coord.split(',')])

            img_url = f"https://maps.googleapis.com/maps/api/staticmap?center={lat},{lon}&zoom={ZOOM}&size={LARGURA}x{ALTURA}&maptype=satellite&key={API_KEY}"
            
            response = requests.get(img_url)
            if response.status_code != 200:
                print(f"  -> ERRO: Falha ao baixar a imagem. Status: {response.status_code}. Pulando.")
                continue

            nome_arquivo = f"{i:04d}.jpg"
            caminho_arquivo = os.path.join(PASTA_SAIDA, nome_arquivo)
            
            with open(caminho_arquivo, 'wb') as f:
                f.write(response.content)
            
            print(f"  -> Imagem salva com sucesso como '{nome_arquivo}'")

        except Exception as e:
            print(f"  -> ERRO INESPERADO ao processar esta linha: {e}. Pulando.")
            continue
        
        time.sleep(DELAY_ENTRE_REQUISICOES)

    print("\n--- Processo Concluído! ---")
    print(f"Novas imagens adicionadas à pasta '{PASTA_SAIDA}'.")

if __name__ == "__main__":
    main()