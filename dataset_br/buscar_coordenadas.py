import requests
import json
import random
import time
import sys

CIDADES_PARA_BUSCAR = [
    "Natal",
    "Mossoró",
    "Assu"
]

PONTOS_POR_CIDADE = 100

ARQUIVO_SAIDA = "coordenadas.txt"

def buscar_coordenadas_por_cidade(cidade, limite):
    """Busca coordenadas do centro de edifícios para uma cidade específica."""
    
    overpass_query = f"""
    [out:json][timeout:60];
    area[name="{cidade}"]["admin_level"="8"]->.searchArea;
    (
      way["building"](area.searchArea);
      node["building"](area.searchArea);
    );
    out center;
    """
    
    overpass_url = "http://overpass-api.de/api/interpreter"
    print(f"Buscando edifícios em '{cidade}'...")
    
    try:
        response = requests.post(overpass_url, data={'data': overpass_query})
        response.raise_for_status()
        data = response.json()
        
        todos_elementos = data.get('elements', [])
        if not todos_elementos:
            print(f"  -> Nenhum edifício encontrado para '{cidade}' na base de dados.")
            return []

        coordenadas_encontradas = []
        for element in todos_elementos:
            if 'center' in element:
                lat, lon = element['center']['lat'], element['center']['lon']
                coordenadas_encontradas.append(f"{lat}, {lon}")
            elif 'lat' in element and 'lon' in element: # Para 'nodes'
                lat, lon = element['lat'], element['lon']
                coordenadas_encontradas.append(f"{lat}, {lon}")

        limite_real = min(limite, len(coordenadas_encontradas))
        amostra_coordenadas = random.sample(coordenadas_encontradas, limite_real)
        
        print(f"  -> {len(amostra_coordenadas)} coordenadas selecionadas para '{cidade}'.")
        return amostra_coordenadas

    except requests.exceptions.RequestException as e:
        print(f"  -> ERRO ao consultar a API para '{cidade}': {e}")
        return []
    except Exception as e:
        print(f"  -> Ocorreu um erro inesperado ao processar '{cidade}': {e}")
        return []


if __name__ == "__main__":
    print("--- Gerador de Coordenadas por Cidade (RN) ---")
    
    coordenadas_finais = []
    for cidade in CIDADES_PARA_BUSCAR:
        coords_cidade = buscar_coordenadas_por_cidade(cidade, PONTOS_POR_CIDADE)
        coordenadas_finais.extend(coords_cidade)
        time.sleep(2) 

    if coordenadas_finais:
        random.shuffle(coordenadas_finais)
        
        with open(ARQUIVO_SAIDA, 'w', encoding='utf-8') as f:
            for coord in coordenadas_finais:
                f.write(coord + '\n')
        print(f"\nSUCESSO! Um total de {len(coordenadas_finais)} coordenadas foram salvas em '{ARQUIVO_SAIDA}'")
    else:
        print("\nFALHA. Nenhuma coordenada foi gerada. Verifique os nomes das cidades e sua conexão.")