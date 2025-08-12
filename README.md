# Projeto 1VA - Plataforma de Criação de Avatares Pixelados

## Descrição
Plataforma web para criação de avatares pixelados personalizados. O usuário insere um texto (prompt) descrevendo o avatar, e a API da Google Cloud gera a imagem pixelada. O sistema suporta operações CRUD (Criar, Listar, Editar, Deletar) para gerenciar avatares. O back-end é implementado em Python com Flask, usando o padrão de projeto Facade para simplificar a integração entre a API de IA, o banco de dados SQLite e o front-end em React.

## Funcionalidades
- Criar: Gera um avatar pixelado a partir de um prompt e salva no banco de dados.
- Listar: Exibe todos os avatares com seus prompts e imagens.
- Editar: Permite alterar o prompt de um avatar e regenerar a imagem.
- Deletar: Remove um avatar do sistema.

## Tecnologias
- Back-end: Python, Flask, padrão Facade.
- IA: API da Google Cloud (geração de imagens).
- Banco de dados: SQLite (relacional).
- Front-end: React.
- Bibliotecas: flask, sqlite3, google-cloud, requests, axios (para chamadas HTTP no React).

## Integrantes
- [Rodrigo Santos do Nascimento]
- [Guilherme Henrique dos Santos]

## Estrutura do Projeto
- backend/: Contém o código Flask, incluindo o Facade e a lógica do CRUD.
- frontend/: Código React para interface do usuário.
- database/: Arquivo SQLite (avatares.db).