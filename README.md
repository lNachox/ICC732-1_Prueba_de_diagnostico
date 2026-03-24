# Recolector de Datos de GitHub

## Ejecutar en terminal
docker-compose up --build

## Dashboard
Local URL: http://localhost:8501 

## Arquitectura de la App
Miner → Redis → Visualizer → Dashboard

## Decisiones
- Redis para hacer un streaming simple
- Regex para parsing ligero
- Docker para portabilidad

## Supuestos
- No se clonan repos completos (para una mejor optimización de búsqueda)
- Se analiza contenido parcial
