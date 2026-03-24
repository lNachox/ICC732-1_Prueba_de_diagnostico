# Recolector de Datos de GitHub

## Ejecutar
docker-compose up --build

## Dashboard
Local URL: http://localhost:8501 

## Arquitectura de la App
Miner → Redis → Visualizer → Dashboard

## Decisiones
- Redis para streaming simple
- Regex para parsing ligero
- Docker para portabilidad

## Supuestos
- No se clonan repos completos (optimización)
- Se analiza contenido parcial