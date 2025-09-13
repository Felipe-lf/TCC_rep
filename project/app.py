import os
import requests
from PIL import Image, ImageDraw
from ultralytics import YOLO
import streamlit as st
from dotenv import load_dotenv
import io

load_dotenv()

Maps_API_KEY = ''

MODEL_PATH = 'best_BR.pt' 

def get_imagem_satelite(lat, lon, zoom=20):
    """Baixa a imagem de satélite da API do Google Maps e retorna o conteúdo."""
    print("Baixando imagem de satélite...")
    img_url = f"https://maps.googleapis.com/maps/api/staticmap?center={lat},{lon}&zoom={zoom}&size=640x640&maptype=satellite&key={Maps_API_KEY}"
    
    try:
        response = requests.get(img_url)
        if response.status_code == 200:
            print("Download da imagem concluído.")
            return response.content
        else:
            print(f"Erro ao baixar imagem: Status {response.status_code}")
            error_message = response.json().get('error', {}).get('message', 'Erro desconhecido.')
            st.error(f"Erro da API do Google: {error_message}")
            return None
    except Exception as e:
        print(f"Erro de conexão ao baixar imagem: {e}")
        st.error(f"Erro de conexão: {e}")
        return None

def processar_deteccao(lat, lon):
    """
    Recebe coordenadas, baixa a imagem, executa o modelo e retorna a imagem com as detecções.
    """
    image_content = get_imagem_satelite(lat, lon)
    if not image_content:
        return None, 0

    img = Image.open(io.BytesIO(image_content))

    model = YOLO(MODEL_PATH)
    results = model(img, conf=0.4) 
    
    draw = ImageDraw.Draw(img)
    num_alvos_detectados = 0
    for result in results:
        num_alvos_detectados += len(result.boxes)
        for box in result.boxes:
            coords = box.xyxy[0].tolist()
            draw.rectangle(coords, outline="yellow", width=3)
            
    return img, num_alvos_detectados

def interface_principal():
    st.set_page_config(page_title="Detector de Painéis Solares", layout="wide")
    st.title("☀️ Detector de Painéis Solares por Imagem de Satélite")
    st.markdown("Uma aplicação para detectar instalações de painéis solares utilizando um modelo YOLOv8.")

    st.sidebar.header("Parâmetros de Análise")
    
    lat_inicial = -5.579883
    lon_inicial = -36.908558

    lat = st.sidebar.number_input("Latitude", value=lat_inicial, format="%.6f")
    lon = st.sidebar.number_input("Longitude", value=lon_inicial, format="%.6f")

    if st.sidebar.button("Analisar Coordenadas"):
        if not Maps_API_KEY:
            st.error("ERRO: Chave da API do Google Maps não configurada. Configure o arquivo .env.")
            return
        if not os.path.exists(MODEL_PATH):
            st.error(f"ERRO: Arquivo do modelo '{MODEL_PATH}' não encontrado.")
            return

        with st.spinner("Processando... Baixando imagem e executando o modelo de IA..."):
            imagem_resultado, total_detectado = processar_deteccao(lat, lon)

        if imagem_resultado:
            st.success(f"Análise concluída! **{total_detectado}** usina(s) solar(es) detectada(s).")
            st.image(imagem_resultado, caption="Resultado da Detecção", use_container_width=True)
        else:
            st.error("Não foi possível processar a imagem para as coordenadas fornecidas.")

if __name__ == "__main__":
    interface_principal()