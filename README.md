# 🚀 Aplicação Flask - Integração Frontend

Este projeto foi desenvolvido como parte da atividade da unidade curricular de **Programação Client-Side**, com o objetivo de servir um frontend previamente criado utilizando o framework Flask.

---

## 📚 Sobre o Projeto

A proposta da atividade consistiu em:

> Utilizar a Situação de Aprendizagem (SA) da UC Programação Client-Side e criar uma aplicação Flask que sirva todo o frontend desenvolvido.

Neste projeto, o Flask foi utilizado para organizar e disponibilizar as páginas HTML através de rotas, simulando a navegação de uma aplicação web real.

---

## ⚙️ Funcionalidades

* Redirecionamento da rota inicial para login
* Navegação entre páginas:

  * Login
  * Cadastro
  * Homepage
  * Página com integração (PokeAPI)
* Estrutura baseada em templates (`render_template`)

---

## 🛠️ Tecnologias Utilizadas

* Python 🐍
* Flask 🌐
* HTML5
* CSS3
* JavaScript

---

## 📂 Estrutura do Projeto

```bash
├── static/          # Arquivos estáticos (CSS, JS, imagens)
├── templates/       # Páginas HTML
├── app.py           # Aplicação Flask
├── requirements.txt # Dependências do projeto
└── .gitignore
```

---

## 🧠 Funcionamento

A aplicação utiliza rotas Flask para servir páginas HTML:

* `/` → redireciona para login
* `/login` → página de login
* `/cadastro` → página de cadastro
* `/homepage` → página principal
* `/pokeapi` → página com consumo de API,  desenvolvida para fins didáticos de aprendizagem sobre integração com APIs.

---

## ▶️ Como Executar o Projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/MariaMan26/Atividades-em-Sala-Flask-render_template-2.git
```

### 2. Acessar a pasta

```bash
cd Atividades-em-Sala-Flask-render_template-2
```

### 3. Criar ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar o ambiente

```bash
venv\Scripts\activate
```

### 5. Instalar dependências

```bash
pip install -r requirements.txt
```

### 6. Executar a aplicação

```bash
python app.py
```

---

## 🌐 Acesso

Abra no navegador:

```bash
http://localhost:5000
```

---

## 📦 Dependências

Principais bibliotecas utilizadas:

* Flask
* Jinja2
* Werkzeug

(Todas listadas em `requirements.txt`)

---

## 👨‍💻 Autor

Desenvolvido por **Caio Gomes**
📌 Projeto acadêmico desenvolvido para fins didáticos na disciplina de Desenvolvimentos de Sistemas Web.

---

## 📌 Observações

* O projeto utiliza `render_template` para renderizar páginas HTML.
* O ambiente virtual (`venv`) não está incluído no repositório.
* Aplicação focada em estrutura e navegação entre páginas.

---
