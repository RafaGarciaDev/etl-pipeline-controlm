# 🔁 ETL Pipeline Orquestrado pelo Control-M

Pipeline ETL completo com extração, transformação e carga. Orquestrado pelo Control-M com arquivos intermediários no Azurite e destino no Supabase.

## 🛠️ Stack
`Python 3.11` `Pandas` `Control-M` `Supabase/PostgreSQL` `Azurite` `Docker` `Linux`

## ⚙️ Como Rodar
```bash
git clone https://github.com/RafaGarciaDev/etl-pipeline-controlm.git
cd etl-pipeline-controlm
docker-compose up -d
python src/pipeline.py
```

## 🧪 Testes
```bash
pytest tests/ -v
```

## 📌 Funcionalidades
- ✅ Extração de dados simulados (mock)
- ✅ Transformação: limpeza, normalização, tipagem
- ✅ Carga no PostgreSQL/Supabase
- ✅ Arquivos intermediários no Azurite
- ✅ Orquestração via Control-M
