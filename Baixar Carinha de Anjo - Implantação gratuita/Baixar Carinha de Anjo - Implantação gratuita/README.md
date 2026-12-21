# Carinha de Anjo - demonstração para Render gratuito

Este pacote é uma **demonstração independente** de preços 2027. Não inclui o backend administrativo experimental v2.9, nem login, matrículas reais, cobranças ou conexão ao Neon. Não é adequado para produção ou dados de crianças.

## Publicar
1. Crie um repositório **privado** vazio no GitHub, por exemplo `carinha-de-anjo-demo`.
2. Extraia este ZIP e envie **os arquivos extraídos na raiz do repositório** (não envie o ZIP como único arquivo).
3. Em https://dashboard.render.com conecte o GitHub e escolha **New > Blueprint** para usar `render.yaml`; confirme que o plano exibido é **Free** antes de criar. Alternativamente, New > Web Service, runtime Python, build `pip install -r requirements.txt`, start `uvicorn main:app --host 0.0.0.0 --port $PORT`, plano Free.
4. Aguarde o deploy e abra a URL `.onrender.com` atribuída pelo Render. Teste `/health` e a página principal.
5. Não ative planos pagos, não insira credenciais de banco, não use nomes de crianças.

## Neon (etapa posterior)
Crie projeto gratuito em https://console.neon.tech, mas **não cole a string de conexão no GitHub**. Quando a integração com banco for validada, use `DATABASE_URL` como variável secreta no Render, com TLS habilitado. Esta demo não acessa o banco, portanto não exige Neon para funcionar.

## Limitações
Render Free suspende serviço após inatividade e pode demorar a acordar. Não há login nem persistência. Para dados reais será necessária uma aplicação auditada, autenticação, controles de acesso, backups e revisão de privacidade.

## Testar localmente
`pip install -r requirements.txt` e `uvicorn main:app --reload`.
