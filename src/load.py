def load(records: list):
    print(f"📤 Carregando {len(records)} registros no Data Warehouse...")
    for r in records:
        print(f"  ✅ {r['id']} | {r['name']} | R${r['value']} | {r['category']}")
    print("✅ Carga finalizada.")
