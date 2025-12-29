🚀 Serverless Web App on AWS (Free Tier)

Aplicación web moderna con backend serverless en AWS, desarrollada con Infraestructura como Código (Terraform), AWS Lambda, API Gateway, DynamoDB y frontend en Next.js.

Este proyecto fue diseñado con foco en Cloud / DevOps, buenas prácticas y uso consciente del AWS Free Tier, ideal como proyecto de portfolio profesional.

🧠 Objetivo del proyecto

Construir una web app fullstack con arquitectura serverless, cumpliendo los siguientes objetivos:

No usar la consola de AWS (todo por código)

Infraestructura reproducible

Backend sin servidores

Persistencia de datos

Frontend moderno y simple

Coste 0 USD (Free Tier)

🏗️ Arquitectura general
Usuario (Browser)
   |
   v
Frontend (Next.js)
   |
   v
API Gateway (HTTP API)
   |
   v
AWS Lambda (Python)
   |
   v
DynamoDB

🧩 Tecnologías utilizadas
Cloud / Backend

AWS Lambda (Python 3.11)

Amazon API Gateway (HTTP API)

Amazon DynamoDB

IAM (mínimos privilegios)

CloudWatch Logs

Infraestructura

Terraform

Infraestructura como Código (IaC)

Frontend

Next.js (App Router)

Fetch API

UI simple y funcional

📁 Estructura del repositorio
serverless-web-app/
├── infra/                 # Infraestructura AWS (Terraform)
│   ├── provider.tf
│   ├── iam.tf
│   ├── lambda.tf
│   ├── api_gateway.tf
│   ├── dynamodb.tf
│   └── outputs.tf
│
├── lambda/                # Código backend
│   ├── handler.py
│   └── lambda.zip
│
├── frontend/              # Aplicación web
│   ├── app/
│   ├── public/
│   └── package.json
│
└── README.md

🧩 Fases del proyecto
🟢 Fase 1 — Infraestructura base

Provider AWS configurado

Backend state manejado por Terraform

Organización clara de recursos

Objetivo: sentar bases sólidas y reproducibles.

🟢 Fase 2 — Backend serverless

Lambda en Python

API Gateway HTTP API

Ruta GET / funcionando

Logs en CloudWatch

Resultado:

curl https://<api-id>.execute-api.amazonaws.com

{"message": "Backend serverless funcionando 🚀"}

🟢 Fase 3 — Persistencia con DynamoDB

Tabla DynamoDB (Free Tier)

IAM con permisos mínimos

Lambda con variables de entorno

CRUD básico (GET / POST)

Ejemplo POST:

curl -X POST https://<api-id>.execute-api.amazonaws.com \
  -H "Content-Type: application/json" \
  -d '{"content":"Item desde POST"}'


Respuesta:

{
  "id": "uuid",
  "content": "Item desde POST"
}

🟢 Fase 4 — Frontend

Next.js App Router

Fetch a API Gateway

Listado de items desde DynamoDB

UI simple, clara y entendible

Objetivo: demostrar integración frontend ↔ backend cloud.

🔐 Seguridad y buenas prácticas

✔ IAM con principio de mínimo privilegio
✔ Variables sensibles fuera del código
✔ Nada configurado manualmente en AWS
✔ Infra versionada
✔ Arquitectura desacoplada

💸 Costos

Este proyecto utiliza exclusivamente servicios incluidos en el AWS Free Tier:

Lambda

API Gateway (HTTP API)

DynamoDB

CloudWatch

💰 Costo estimado: 0 USD




👤 Autor

Valentín Sosa
Cloud / DevOps Trainee
Proyecto realizado con foco en aprendizaje práctico y portfolio profesional.
