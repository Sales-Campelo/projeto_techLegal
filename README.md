# ⚖️ TechLegal API - Gestão de Processos Jurídicos

Uma API RESTful robusta desenvolvida para o ecossistema jurídico (LegalTech), focada em segurança, integridade de dados e arquitetura de microserviços. 

Este back-end atua como o serviço central de gestão de casos, fornecendo dados estruturados e seguros para aplicações clientes (como painéis web em Vue.js e aplicativos mobile em React Native).

## 🚀 Tecnologias Utilizadas
* **Linguagem:** Python 3
* **Framework:** Django & Django REST Framework (DRF)
* **Segurança:** JSON Web Tokens (JWT) via `djangorestframework-simplejwt`
* **Banco de Dados:** SQLite (Ambiente de Desenvolvimento)

## ⚙️ Funcionalidades Implementadas
- [x] **CRUD Completo:** Criação, leitura, atualização e exclusão de processos jurídicos.
- [x] **Validação de Dados:** Regras de negócio estritas no Serializer (ex: bloqueio de números de processo inválidos).
- [x] **Autenticação Segura:** Proteção de rotas utilizando JWT, garantindo que apenas usuários autenticados acessem dados sensíveis.

## 🛠️ Como executar o projeto localmente

Siga os passos abaixo para "hidratar" o projeto e rodá-lo em qualquer máquina:

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git](https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git)
   cd NOME-DO-REPOSITORIO
Crie e ative o ambiente virtual:

Bash
python -m venv venv
# No Windows:
venv\Scripts\activate
# No Linux/Mac:
source venv/bin/activate
Instale as dependências:

Bash
pip install -r requirements.txt
Configure o banco de dados (Migrations):

Bash
python manage.py migrate
Crie um usuário administrador (Opcional, para testes):

Bash
python manage.py createsuperuser
Inicie o servidor local:

Bash
python manage.py runserver
🔗 Endpoints Principais da API
POST /api/token/ - Gera os tokens JWT de acesso (access) e renovação (refresh).

POST /api/token/refresh/ - Renova o token de acesso expirado.

GET /api/processos/ - Lista todos os processos (Exige Header: Authorization: Bearer <token>).

POST /api/processos/ - Cria um novo processo (Exige Header: Authorization: Bearer <token>).

Desenvolvido como parte de um estudo avançado em Engenharia de Software e Arquitetura de Back-end
