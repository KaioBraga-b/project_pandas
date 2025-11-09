import psycopg2
import pandas as pd
from io import StringIO
from Transform import get_final_dataframe   


def load_to_postgresql(df):
    host = "localhost"
    database = ""
    username = ""
    password = ""
    pwd = "admin"
    port_id = "5432"
    
    conn = None

    try:    
        conn = psycopg2.connect(
            host=host,
            database=database,
            user=username,
            password=password,
            port=port_id)

        print("\n✔️ Conexão com o banco de dados estabelecida para a carga.")

        with conn.cursor() as cur:
            create_table_query = """
            CREATE TABLE IF NOT EXISTS personagens_aot (
                "ID Personagem" VARCHAR(255) PRIMARY KEY,
                "Nome" VARCHAR(255),
                "Especie" VARCHAR(255),
                "Gênero" VARCHAR(255),
                "Idade" VARCHAR(255),
                "Status" VARCHAR(255)
            );
            """
            cur.execute(create_table_query)
            print("✔️ Tabela 'personagens_aot' verificada/criada com sucesso.")
            
            # 2. Limpa os dados existentes na tabela (para uma nova carga)
            cur.execute("TRUNCATE TABLE personagens_aot;")
            print("✔️ Tabela 'personagens_aot' limpa para nova carga.")
            buffer = StringIO()
            df.to_csv(buffer, index=False, header=False, na_rep='NULL')
            buffer.seek(0)
            cur.copy_from(buffer, 'personagens_aot', sep=',', null='NULL', columns=df.columns)
        conn.commit()
        print(f"✔️ {len(df)} linhas carregadas com sucesso para o PostgreSQL.")

    except (Exception, psycopg2.Error) as error:
        print(f"❌ Erro ao carregar dados para o PostgreSQL: {error}")
        if conn:
                conn.rollback() # Desfaz a transação em caso de erro
    finally:
        if conn:
            conn.close()
            print("Conexão com o banco de dados fechada.")


if __name__ == "__main__":
    print("Iniciando o processo de carga...")
    final_df = get_final_dataframe()

    if not final_df.empty:
        load_to_postgresql(final_df)
    else:
        print("❌ O processo de carga não foi executado, pois o DataFrame está vazio.")