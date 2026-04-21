# Lista de Compras com IA (Flask + Gemini)

Projeto web desenvolvido em Python utilizando Flask, com sistema de login, lista de compras dinâmica e integração com Inteligência Artificial (Google Gemini) para geração automática de itens.

---

## Funcionalidades

* Sistema de login simples (validação por idade)
* Adição manual de itens na lista
* Geração automática de lista com IA
* Atualização dinâmica da lista
* Logout de usuário
* Interface web simples com HTML + CSS

---

## Inteligência Artificial

A aplicação utiliza a API do Google Gemini para gerar listas automaticamente.

Exemplo:

* Entrada: `churrasco`
* Saída:

  * carne
  * carvão
  * sal grosso
  * bebida

---

## Tecnologias utilizadas

* Python
* Flask
* HTML / CSS
* Google Generative AI (Gemini API)

---

## Estrutura do projeto

```text
projeto/
├── app.py
├── templates/
│   ├── index.html
│   └── login.html
```

---

## Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/NOME-DO-REPO.git
cd NOME-DO-REPO
```

---

### 2. Instale as dependências

```bash
pip install flask google-generativeai
```

---

### 3. Configure sua API Key

No arquivo `app.py`, substitua:

```python
genai.configure(api_key="SUA_API_KEY_AQUI")
```

Por sua chave real do Google Gemini.

---

### 4. Execute o projeto

```bash
python app.py
```

---

### 5. Acesse no navegador

```text
http://127.0.0.1:5000/login
```

---

## Observações

* A API Key não deve ser exposta em projetos públicos (recomenda-se uso de `.env`)
* Este projeto é didático e não possui sistema de autenticação completo

---

## Melhorias futuras

* Remover itens da lista
* Persistência com banco de dados (SQLite)
* Interface mais moderna (CSS/Bootstrap)
* Sistema de login com senha
* IA mais avançada (categorização de itens)

---

## Autor

Gabriel Apolinário

---

## Licença

Este projeto é livre para uso educacional.
