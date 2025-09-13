# ☀️ Detector de Painéis Solares com YOLOv8 e Imagens de Satélite

## 📖 Sobre o Projeto

Este repositório contém o código-fonte do meu Trabalho de Conclusão de Curso (TCC) em Engenharia Elétrica. O projeto consiste em um sistema completo para a detecção automática de painéis solares fotovoltaicos em áreas urbanas e rurais, utilizando imagens de satélite e um modelo de visão computacional de última geração.

A aplicação possui uma interface web interativa onde o usuário pode fornecer coordenadas geográficas (latitude e longitude) e, em tempo real, o sistema baixa a imagem de satélite correspondente via API do Google Maps, processa-a com um modelo **YOLOv8** treinado especificamente para esta tarefa, e exibe a imagem com os painéis solares detectados e demarcados.

O objetivo principal é criar uma ferramenta que possa auxiliar no mapeamento da capacidade de geração de energia distribuída, planejamento urbano e estudos de potencial energético solar.

## ✨ Funcionalidades Principais

* **Interface Web Interativa:** Construída com Streamlit para uma experiência de usuário simples e direta.
* **Busca por Coordenadas:** Permite que o usuário analise qualquer local do mundo fornecendo sua latitude e longitude.
* **Detecção em Tempo Real:** A análise é feita sob demanda, fornecendo resultados em poucos segundos.
* **Modelo de IA Especializado:** Utiliza um modelo YOLOv8 que passou por *fine-tuning* com um dataset de imagens de satélite do Rio Grande do Norte - Brasil, garantindo maior acurácia para a realidade local.
* **Visualização Clara:** Exibe a imagem processada com caixas delimitadoras (`bounding boxes`) nos painéis encontrados e informa a contagem total.

## 🛠️ Tecnologias Utilizadas

O projeto foi construído utilizando as seguintes tecnologias e bibliotecas:

| Tecnologia | Descrição |
| :--- | :--- |
| **Python** | Linguagem de programação principal. |
| **Streamlit** | Framework para a criação da interface web. |
| **PyTorch** | Base do framework Ultralytics para o modelo de IA. |
| **YOLOv8 (Ultralytics)** | Arquitetura de detecção de objetos utilizada. |
| **Pillow (PIL)** | Biblioteca para manipulação de imagens (desenhar as caixas). |
| **Requests** | Biblioteca para fazer as requisições à API do Google Maps. |
| **Google Maps Static API**| Serviço para obtenção das imagens de satélite. |
| **Dotenv** | Para gerenciamento seguro das chaves de API. |