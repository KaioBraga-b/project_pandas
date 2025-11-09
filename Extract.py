import requests
import json 
import os

pasta_destino = "detalhes personagens"

if not os.path.exists(pasta_destino):
    os.makedirs(pasta_destino)
    print(f"Pasta '{pasta_destino}' criada com sucesso.")
else:
    print(f"A pasta '{pasta_destino}' já existe.")
    
base_url = "https://api.attackontitanapi.com/characters"

for character_id in range(1, 301):
    details_url = f"{base_url}/{character_id}"
    print(f"Buscando detalhes para o ID: {character_id}...")
    try:
        details_response = requests.get(details_url)
        details_response.raise_for_status()
        character_details = details_response.json()
        
        if character_details:
            file_path = os.path.join(pasta_destino, f"character_{character_id}.json")
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(character_details, f, ensure_ascii=False, indent=4)
            print(f"✔️ Sucesso! Detalhes do personagem {character_id} salvos em '{file_path}'")
        else:
            print(f"❌ Nenhum detalhe encontrado para o ID {character_id}.")
            break # Encerra o loop, pois não há mais personagens.

    except requests.exceptions.HTTPError as http_err:
        if http_err.response.status_code == 404:
            print(f"❌ ID {character_id} não encontrado. Fim da lista de personagens.")
            break # Encerra o loop, pois não há mais personagens.
        else:
            print(f"❌ Erro HTTP para o ID {character_id}: {http_err.response.status_code} - {http_err.response.reason}")
    except requests.exceptions.RequestException as req_err:
        print(f"❌ Erro de requisição para o ID {character_id}: {req_err}")
    except Exception as e:
        print(f"❌ Ocorreu um erro inesperado ao salvar o arquivo do ID {character_id}: {e}")

print("Processo concluído.")
