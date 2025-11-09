import pandas as pd
import json 
import os 
from tabulate import tabulate
from pandas import json_normalize

#Bronze

def save_to_json(data, folder_path, file_name):

    if not data:
        print("A lista de dados está vazia, não há o que salvar.")
        return
    output_file_path = os.path.join(folder_path, file_name)
    
    if os.path.exists(output_file_path):
        print(f"⚠️ O arquivo '{output_file_path}' já existe. Nenhuma alteração será feita.")
        return
    try:
        with open(output_file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"✔️ Arquivo de visualização '{output_file_path}' criado com sucesso.")
    except Exception as e:
        print(f"❌ Erro ao salvar o arquivo de visualização: {e}")

def load_character_details(pasta_origem):
    todos_personagens = []

    print(f"Iniciando o carregamento dos arquivos da pasta: '{pasta_origem}'...")

    for charecter_id in range (1, 301):
        file_path = os.path.join(pasta_origem, f"character_{charecter_id}.json")
        if os.path.exists(file_path):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    character_data = json.load(f)
                    todos_personagens.append(character_data)
            except json.JSONDecodeError:
                print(f"❌ Ocorreu um erro ao ler o arquivo do ID {charecter_id}: {json.JSONDecodeError}")
        else: 
            print(f"❌ Arquivo para o ID {charecter_id} não encontrado. Fim da lista de personagens.")
            break # Encerra o loop, pois não há mais personagens.
    print(f"✔️ Sucesso! {len(todos_personagens)} personagens carregados.")
    save_to_json(todos_personagens, pasta_origem, "all_characters_data.json")
    return todos_personagens

#Silver

def transform_to_dataframe(data_list):
    # Converte uma lista de dicionários em um DataFrame do Pandas
    if not data_list:
        print("A lista de dados está vazia. Não é possível criar o DataFrame.")
        return pd.DataFrame() # Retorna um DataFrame vazio
    df = json_normalize(data_list, sep='_')
    return df

def selected_columns(df):
    selected_cols = ['id', 'name', 'species', 'gender', 'age', 'status']
    # Filtra apenas as colunas que existem no DataFrame para evitar erros
    existing_cols = [col for col in selected_cols if col in df.columns]
    return df[existing_cols]

def flatten_species_column(df):
    if 'species' in df.columns:
        df['species'] = df['species'].apply(lambda x: x[0] if isinstance(x, list) and len(x) > 0 else None)
    return df

#Gold

def renamed_colums(df):
    renamed_df = df.rename(columns={
        'id' : 'ID Personagem',
        'name' : 'Nome',
        'species' : 'Especie',
        'gender' : 'Gênero',
        'age' : 'Idade',
        'status' : 'Status',
       })
    return renamed_df

def translate_species(df):
    if 'Especie' in df.columns:
        translation_specie = {
            'Human': 'Humano',
            'Intelligent Titan': 'Titã Inteligente',
            'Titan (formerly human)': 'Titã (antigo humano)',
            'Horse': 'Cavalo',
            'Human with Titan Ability': 'Humano com Habilidade de Titã',
            'Titan': 'Titã',
            'Unknown': 'Desconhecido'
        }
        df['Especie'] = df['Especie'].replace(translation_specie)
    return df

def translate_gender(df):
    if 'Gênero' in df.columns:
        translation_gender = {
            'Male': 'Homem',
            'Female': 'Mulher',
            'Unknown': 'Desconhecido'
        }
        df['Gênero'] = df['Gênero'].replace(translation_gender)
    return df

def translate_status(df):
    if 'Status' in df.columns:
        translation_status = {
            'Deceased': 'Morto',
            'Alive': 'Vivo',
            'Unknown': 'Desconhecido'
        }
        df['Status'] = df['Status'].replace(translation_status)
    return df


def get_final_dataframe():
    pasta_origem = "detalhes personagens"
    character_data = load_character_details(pasta_origem)
    # 2. Transformação: Cria o DataFrame
    df = transform_to_dataframe(character_data)
    
    if not df.empty:
        # A sequência de transformação agora está correta e encadeada
        df = flatten_species_column(df)
        df = selected_columns(df)
        df = renamed_colums(df)
        df = translate_species(df)
        df = translate_gender(df)
        final_df = translate_status(df)
        
        # 4. Exibe o resultado final
        print("\n--- DataFrame Final ---")
        print(tabulate(final_df.head(10), headers='keys', tablefmt='fancy_grid'))
        return final_df
    else:
        print("\nO DataFrame não foi criado, pois a lista de dados estava vazia.")
        return pd.DataFrame()

if __name__ == "__main__":
    get_final_dataframe()