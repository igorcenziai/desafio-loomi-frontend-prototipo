# Usa a imagem oficial Python como base
FROM python:3.13-slim

# Define o diretório de trabalho no container
WORKDIR /app

# Copia os arquivos de requirements (ou equivalente) primeiro para instalar dependências
COPY requirements.txt .

# Instala dependências
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copia todo o restante do projeto para o container
COPY . .

# Expõe a porta padrão do Streamlit
EXPOSE 8501

# Define a variável de ambiente para não abrir navegador no container
ENV STREAMLIT_SERVER_HEADLESS=true
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ENABLECORS=false

CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
