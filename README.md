# Mini API HTTPS – Alpha EdTech

Este projeto é uma **Mini API HTTPS** desenvolvida como parte da grade de estudos da **Alpha EdTech**, na disciplina de Introdução a Redes e Internet, ministrada pelo professor **Kenji Taniguchi**.

O objetivo do projeto é aplicar, na prática, os conceitos estudados sobre:

- Criptografia simétrica e assimétrica  
- Certificados digitais (X.509)  
- Chave privada e chave pública  
- Handshake TLS  
- HTTPS  
- Integridade (hashes)  
- Segurança na camada de transporte  
- Cliente e servidor HTTPS  
- Prevenção contra ataques Man-in-the-Middle  
- Validação de certificados  

Tudo foi implementado usando **Python**, com criptografia e geração de certificado totalmente feita no lado do desenvolvedor, sem depender de ferramentas externas como OpenSSL.

---

## 📌 Funcionalidades do projeto

### 1. **Geração de certificado TLS e chave privada**
O arquivo `generate_cert.py` cria:

- `key.pem` → chave privada RSA  
- `cert.pem` → certificado X.509 autoassinado  

Esses arquivos são utilizados pelo servidor HTTPS durante o handshake TLS.

---

### 2. **Servidor HTTPS**
O arquivo `server.py` implementa:

- Um servidor HTTP básico com `HTTPServer`  
- Um contexto TLS moderno usando `ssl.SSLContext`  
- Carregamento do certificado e chave  
- Um endpoint simples `/` respondendo JSON

Aqui ocorre o **handshake TLS**, onde:
- o navegador valida o certificado,  
- o servidor comprova que possui a chave privada correspondente,  
- e uma chave de sessão simétrica é estabelecida.

---

### 3. **Cliente HTTPS**
O arquivo `client.py` faz uma requisição HTTPS para o servidor local, validando o certificado com:

```python
verify="cert.pem"
```
Isso simula uma proteção contra Man-in-the-Middle, já que apenas o certificado correto é aceito.

### 4. **Criptografia simétrica + integridade**

O arquivo crypto_test.py demonstra:

Criptografia com AES/Fernet

Hashing com SHA-256

Verificação de integridade após descriptografia

Conceitos aplicados:

Confidencialidade

Integridade

Não repúdio

### 5. **Criptografia assimétrica (RSA)**

O arquivo rsa_test.py gera:

chave privada

chave pública

Mostrando como funciona a base dos certificados e do TLS.

### 6. **Servidor HTTPS alternativo**

O arquivo test_https.py é uma versão minimalista do servidor, usado para diagnóstico e testes rápidos.

🚀 <H1> Como executar o projeto</H1>
### 1. **Instale as dependências**

```
pip install cryptography pycryptodome requests
```
### 2. **Gere o certificado**

```
python generate_cert.py
```
### 3. **Rode o servidor HTTPS**

```
python server.py
```
### 4. **Teste no navegador**

```
https://127.0.0.1:4443
```
(Atenção: navegadores alertarão sobre certificado autoassinado — isso é normal para ambiente local.)
### 5. **Teste o cliente HTTPS**

```
python client.py
```
### 6. **Teste a criptografia**

```
python crypto_test.py
```
### 7. **Teste RSA**

```
python rsa_test.py
```
<br>
📁 Estrutura do projeto

```
Mini_API_HTTPS/
│── server.py
│── client.py
│── crypto_test.py
│── rsa_test.py
│── generate_cert.py
│── test_https.py
│── cert.pem
│── key.pem
│── README.md
└── .gitignore
```
🔐 Conceitos aplicados (resumo)

* HTTPS = HTTP + TLS

* TLS fornece criptografia, integridade, autenticação

* Certificado X.509 identifica o servidor

* Chave privada comprova autenticidade durante o handshake

* RSA → criptografia assimétrica

* AES/Fernet → criptografia simétrica

* SHA-256 → hashing

* TLS handshake → troca de chaves + validação da identidade

* Certificado autoassinado → alerta no navegador (normal)
<br>
🧑‍🏫 Créditos

Projeto desenvolvido para estudos na
Alpha EdTech – Formação em Tecnologia,
disciplina ministrada pelo professor **Kenji Taniguchi**.
