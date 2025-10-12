# 🎨 Galeria de Avatares Pixelados - Projeto Padrões de Projeto (1AV/2AV)

## 📋 Descrição do Projeto

Plataforma web para criação automática de avatares pixelados personalizados, inspirados em jogos retro como Stardew Valley, Kirby e Celeste. O usuário descreve o avatar desejado através de um texto (prompt), e o sistema utiliza inteligência artificial para gerar uma imagem pixel art única e criativa.

O projeto implementa um sistema completo de CRUD (Create, Read, Update, Delete) para gerenciamento de avatares, com backend em Python utilizando o **padrão de projeto Facade (Fachada)** para simplificar e centralizar a comunicação entre múltiplos subsistemas complexos.

---

## 👥 Integrantes do Grupo

- **Rodrigo Santos do Nascimento**
- **Guilherme Henrique dos Santos**

---

## 🎯 Padrão de Projeto Utilizado: **Facade (Fachada)**

### Por que escolhemos o Facade?

O padrão **Facade** foi escolhido para simplificar a interação entre três subsistemas complexos:

1. **API de Inteligência Artificial** (Hugging Face - Stable Diffusion XL)
2. **Banco de Dados SQLite** (gerenciamento de avatares)
3. **Sistema de Arquivos** (armazenamento de imagens)

### Como o Facade foi implementado?

A classe `AvatarFachada` atua como uma **interface unificada** que:

- Abstrai a complexidade da geração de prompts aprimorados com variações aleatórias de estilo, poses e paletas de cores
- Gerencia chamadas à API do Hugging Face com tratamento de erros
- Controla operações de banco de dados (inserção, atualização, exclusão, consulta)
- Coordena o salvamento e remoção de arquivos de imagem no sistema
- Retorna respostas padronizadas para o frontend

**Benefícios:**
- O frontend e a API Flask interagem apenas com a fachada, sem precisar conhecer detalhes internos
- Facilita manutenção e testes
- Reduz acoplamento entre componentes
- Centraliza lógica de negócio

---

## ✨ Funcionalidades

### CRUD Completo de Avatares

| Operação | Descrição | Endpoint |
|----------|-----------|----------|
| **Criar** | Gera um avatar pixelado a partir de um prompt e salva no banco de dados | `POST /avatares` |
| **Listar** | Exibe todos os avatares cadastrados com imagens e prompts | `GET /avatares` |
| **Editar** | Permite alterar o prompt de um avatar existente e regenerar a imagem | `PUT /avatares/<id>` |
| **Deletar** | Remove um avatar do sistema (banco de dados e arquivo de imagem) | `DELETE /avatares/<id>` |

### Recursos Adicionais

- **Geração Inteligente de Prompts:** O sistema enriquece automaticamente o prompt do usuário com estilos, poses e paletas de cores aleatórias para gerar avatares variados e criativos
- **Interface Moderna e Responsiva:** Design clean com paleta de cores personalizada, animações de loading e feedback visual
- **Visualização Imediata:** Após criar um avatar, a imagem é exibida instantaneamente na galeria
- **Modo de Edição Inline:** Ao clicar em "Editar", o prompt original é carregado no campo de texto para facilitar ajustes

---

## 🛠️ Tecnologias Utilizadas

### Backend
- **Linguagem:** Python 3.x
- **Framework Web:** Flask 3.1.2
- **Banco de Dados:** SQLite (relacional)
- **API de IA:** Hugging Face Inference API (Stable Diffusion XL Base 1.0)
- **Bibliotecas principais:**
  - `flask-cors` - habilita CORS para comunicação frontend-backend
  - `requests` - chamadas HTTP à API do Hugging Face
  - `python-dotenv` - gerenciamento de variáveis de ambiente
  - `pillow` - manipulação de imagens (se necessário)

### Frontend
- **Framework:** React 19.1.1
- **Bundler:** Vite 7.1.7
- **Biblioteca HTTP:** Axios 1.12.2
- **Estilização:** CSS puro com design moderno e clean

### Infraestrutura
- **Controle de Versão:** Git/GitHub
- **Armazenamento de Imagens:** Sistema de arquivos local (`backend/static/imagens/`)

---

## 📁 Estrutura do Projeto

```
padroes-projetos-av1-desatinar/
│
├── backend/                      # Backend Python com Flask
│   ├── app.py                    # Aplicação Flask principal (endpoints da API)
│   ├── fachada.py                # Implementação do padrão Facade
│   ├── setup_database.py         # Script para criação do banco de dados
│   ├── requirements.txt          # Dependências Python
│   ├── .env                      # Variáveis de ambiente (não versionado)
│   ├── static/
│   │   └── imagens/              # Imagens dos avatares gerados
│   └── __pycache__/              # Cache Python
│
├── frontend/                     # Frontend React
│   ├── src/
│   │   ├── App.jsx               # Componente principal da aplicação
│   │   ├── App.css               # Estilos globais e modernos
│   │   ├── api.jsx               # Funções de comunicação com backend
│   │   ├── GaleriaAvatares.jsx   # Componente de exibição dos avatares
│   │   ├── FormularioAvatar.jsx  # Componente do formulário de criação/edição
│   │   └── main.jsx              # Entry point do React
│   ├── public/                   # Arquivos públicos
│   ├── index.html                # HTML principal
│   ├── package.json              # Dependências Node.js
│   ├── vite.config.js            # Configuração do Vite
│   └── node_modules/             # Módulos Node.js
│
├── database/                     # Banco de dados SQLite
│   └── avatares.db               # Banco de dados com tabela de avatares
│
└── README.md                     # Este arquivo
```

---

## 🗄️ Estrutura do Banco de Dados

### Tabela: `avatares`

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | INTEGER (PK, AUTO INCREMENT) | Identificador único do avatar |
| `prompt` | TEXT (NOT NULL) | Descrição textual fornecida pelo usuário |
| `caminho_imagem` | TEXT (NOT NULL) | Caminho relativo da imagem no servidor |
| `criado_em` | TIMESTAMP (DEFAULT CURRENT_TIMESTAMP) | Data e hora de criação |

---

## 🚀 Como Executar o Projeto

### Pré-requisitos

- Python 3.8 ou superior
- Node.js 16.x ou superior
- Conta no Hugging Face (para obter API key)

### 1. Configurar o Backend

```bash
# Navegar até a pasta backend
cd backend

# Criar ambiente virtual Python
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Configurar variável de ambiente
# Criar arquivo .env na pasta backend com:
CHAVE_API_HUGGING_FACE=seu_token_aqui

# Criar banco de dados (executar apenas uma vez)
python setup_database.py

# Executar servidor Flask
python app.py
```

O backend estará rodando em `http://localhost:5000`

### 2. Configurar o Frontend

```bash
# Em outro terminal, navegar até a pasta frontend
cd frontend

# Instalar dependências
npm install

# Executar servidor de desenvolvimento
npm run dev
```

O frontend estará rodando em `http://localhost:5173`

### 3. Obter API Key do Hugging Face

1. Acesse [Hugging Face](https://huggingface.co/)
2. Crie uma conta (se não tiver)
3. Vá em Settings → Access Tokens
4. Crie um novo token com permissão de "read"
5. Copie o token e coloque no arquivo `.env` do backend

---

## 🎮 Como Usar

1. Abra o navegador em `http://localhost:5173`
2. Digite uma descrição criativa no campo de texto (ex: "blue whale", "menino negro fofo", "duende mágico")
3. Clique em "Criar Avatar" e aguarde alguns segundos
4. O avatar gerado aparecerá automaticamente na galeria
5. Use os botões "Editar" e "Excluir" para gerenciar seus avatares

---

## 🎨 Paleta de Cores

A interface utiliza uma paleta moderna e vibrante:

- **Vermelho Escuro:** `#991915` - Botões de exclusão e mensagens de erro
- **Off-White:** `#F6F5F1` - Fundo da aplicação
- **Azul Profundo:** `#034088` - Botão principal e texto de destaque
- **Amarelo Vibrante:** `#FAB900` - Botões de edição e bordas de imagem
- **Preto Suave:** `#1F1B20` - Texto principal

---

## 📝 Endpoints da API

### `GET /avatares`
Retorna lista de todos os avatares

**Resposta (200):**
```json
[
  {
    "id": 1,
    "prompt": "blue whale",
    "caminho_imagem": "static/imagens/avatar_abc123.png",
    "url_imagem": "static/imagens/avatar_abc123.png",
    "criado_em": "2025-10-12 19:00:00"
  }
]
```

### `POST /avatares`
Cria um novo avatar

**Requisição:**
```json
{
  "prompt": "duende mágico"
}
```

**Resposta (200):**
```json
{
  "success": true,
  "message": "Avatar criado com sucesso!",
  "url_imagem": "static/imagens/avatar_xyz789.png"
}
```

### `PUT /avatares/<id>`
Edita um avatar existente

**Requisição:**
```json
{
  "prompt": "duende mágico feliz"
}
```

**Resposta (200):**
```json
{
  "success": true,
  "message": "Avatar atualizado com sucesso!"
}
```

### `DELETE /avatares/<id>`
Deleta um avatar

**Resposta (200):**
```json
{
  "success": true,
  "message": "Avatar deletado com sucesso."
}
```

---

## 🧪 Testes (2AV)

*[Seção a ser implementada na 2AV com testes unitários do backend]*

Planejamento:
- Testes da classe `AvatarFachada`
- Testes dos endpoints Flask
- Testes de integração com banco de dados
- Mocks da API do Hugging Face

---

## 🔮 Melhorias Futuras (2AV)

- [ ] Implementar testes unitários completos
- [ ] Adicionar autenticação de usuários
- [ ] Criar galeria pública de avatares compartilhados
- [ ] Permitir download de avatares em diferentes resoluções
- [ ] Implementar histórico de edições
- [ ] Adicionar filtros e busca na galeria
- [ ] Suporte a diferentes estilos de pixel art (8-bit, 16-bit, 32-bit)
- [ ] Sistema de favoritos

---

## 📚 Referências

- [Padrão Facade - Refactoring Guru](https://refactoring.guru/pt-br/design-patterns/facade)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [Hugging Face Inference API](https://huggingface.co/docs/api-inference/index)
- [Stable Diffusion XL](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0)

---

## 📄 Licença

Este projeto foi desenvolvido para fins acadêmicos como parte da disciplina de Padrões de Projeto.

---

## 🙏 Agradecimentos

Agradecemos ao professor pelo apoio durante o desenvolvimento deste projeto!