from extract import extract
from transform import transform
from load import load

def run():
    print("🚀 Iniciando Pipeline ETL...")
    records = extract()
    print(f"📥 {len(records)} registros extraídos")
    transformed = transform(records)
    print(f"🔄 {len(transformed)} registros transformados")
    load(transformed)
    print("🏁 Pipeline concluído com sucesso!")

if __name__ == "__main__":
    run()
