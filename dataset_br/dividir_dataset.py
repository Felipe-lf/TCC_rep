import os
import random
import shutil
import sys

PASTA_IMAGENS_ORIGEM = "dataset_imagens_br"

PASTA_LABELS_ORIGEM = "labels"

PASTA_SAIDA = "dataset_brasil_organizado"

RATIO_TREINO = 0.8
RATIO_VALIDACAO = 0.1
RATIO_TESTE = 0.1

def main():
    """Função principal para organizar e dividir o dataset de pastas separadas."""
    print("--- Script para Divisão Automática de Dataset YOLO (Pastas Separadas) ---")

    if RATIO_TREINO + RATIO_VALIDACAO + RATIO_TESTE != 1.0:
        print("\nERRO: A soma dos ratios (TREINO, VALIDACAO, TESTE) deve ser exatamente 1.0.")
        sys.exit(1)

    print(f"\nCriando estrutura de pastas em '{PASTA_SAIDA}'...")
    try:
        path_images = os.path.join(PASTA_SAIDA, "images")
        path_labels = os.path.join(PASTA_SAIDA, "labels")
        path_images_train = os.path.join(path_images, "train")
        path_images_val = os.path.join(path_images, "val")
        path_images_test = os.path.join(path_images, "test")
        path_labels_train = os.path.join(path_labels, "train")
        path_labels_val = os.path.join(path_labels, "val")
        path_labels_test = os.path.join(path_labels, "test")
        
        for path in [path_images_train, path_images_val, path_images_test, path_labels_train, path_labels_val, path_labels_test]:
            os.makedirs(path, exist_ok=True)
        print("Estrutura de pastas criada com sucesso.")
    except OSError as e:
        print(f"\nERRO: Não foi possível criar as pastas. Detalhe: {e}")
        sys.exit(1)

    print(f"\nLendo imagens da pasta '{PASTA_IMAGENS_ORIGEM}'...")
    try:
        nomes_imagens = [f for f in os.listdir(PASTA_IMAGENS_ORIGEM) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        if not nomes_imagens:
            print(f"AVISO: Nenhuma imagem encontrada em '{PASTA_IMAGENS_ORIGEM}'. O script será encerrado.")
            sys.exit(0)
        
        random.shuffle(nomes_imagens)
        total_imagens = len(nomes_imagens)
        print(f"Encontradas e embaralhadas {total_imagens} imagens.")
    except FileNotFoundError:
        print(f"\nERRO: A pasta de imagens '{PASTA_IMAGENS_ORIGEM}' não foi encontrada.")
        sys.exit(1)

    idx_treino = int(total_imagens * RATIO_TREINO)
    idx_validacao = idx_treino + int(total_imagens * RATIO_VALIDACAO)
    
    arquivos_treino = nomes_imagens[:idx_treino]
    arquivos_validacao = nomes_imagens[idx_treino:idx_validacao]
    arquivos_teste = nomes_imagens[idx_validacao:]

    print("\nDivisão planejada:")
    print(f"  - Arquivos de Treino: {len(arquivos_treino)}")
    print(f"  - Arquivos de Validação: {len(arquivos_validacao)}")
    print(f"  - Arquivos de Teste: {len(arquivos_teste)}")

    def copiar_arquivos(lista_arquivos, destino_img, destino_label):
        for nome_img in lista_arquivos:
            nome_base = os.path.splitext(nome_img)[0]
            nome_label = f"{nome_base}.txt"
            
            origem_img_path = os.path.join(PASTA_IMAGENS_ORIGEM, nome_img)
            origem_label_path = os.path.join(PASTA_LABELS_ORIGEM, nome_label)
            
            destino_img_path = os.path.join(destino_img, nome_img)
            destino_label_path = os.path.join(destino_label, nome_label)

            if os.path.exists(origem_img_path):
                shutil.copy2(origem_img_path, destino_img_path)
            else:
                print(f"  -> AVISO: Imagem '{nome_img}' não encontrada na pasta de origem. Pulando.")
                continue

            if os.path.exists(origem_label_path):
                shutil.copy2(origem_label_path, destino_label_path)
            else:
                print(f"  -> AVISO: Arquivo de label '{nome_label}' não encontrado para a imagem '{nome_img}'. A imagem foi copiada mesmo assim.")
    
    print("\nIniciando cópia dos arquivos...")
    copiar_arquivos(arquivos_treino, path_images_train, path_labels_train)
    print(f"- {len(arquivos_treino)} pares de treino processados.")
    copiar_arquivos(arquivos_validacao, path_images_val, path_labels_val)
    print(f"- {len(arquivos_validacao)} pares de validação processados.")
    copiar_arquivos(arquivos_teste, path_images_test, path_labels_test)
    print(f"- {len(arquivos_teste)} pares de teste processados.")

    print("\n--- Processo Concluído! ---")
    print(f"Seu dataset foi organizado com sucesso na pasta '{PASTA_SAIDA}'.")

if __name__ == "__main__":
    main()