# Ligar o login com Google (passo a passo)

O código já está pronto. O botão "Continuar com Google" só aparece depois de fazeres os passos 1 a 4.

## 1. Tabela no Supabase

No SQL Editor do Supabase:

```sql
create table if not exists oauth_profiles (
  email text primary key,
  plan text not null default 'free',
  premium_until date,
  stripe_customer_id text,
  created_at timestamptz default now()
);

-- Validade do Premium também para quem entra com email/password
alter table profiles add column if not exists premium_until date;

-- Segurança: RLS ligado e SEM políticas. Ninguém acede pelo browser;
-- só a app (no servidor, com a chave service_role) lê e escreve.
alter table oauth_profiles enable row level security;
```

## 2. Chave service_role

Supabase, Project Settings, API Keys, separador "Legacy API keys": copia a **service_role** key.

Atenção: esta chave dá acesso total à base de dados. Vai SÓ para os Secrets (passo 4). Nunca no código, nunca no GitHub, nunca em chats.

## 3. Cliente OAuth da Google

1. console.cloud.google.com, cria um projeto (ex.: "Freenomics").
2. APIs & Services, OAuth consent screen: tipo External, nome da app, o teu email. Publica a app ("In production"), senão só contas de teste conseguem entrar.
3. Credentials, Create credentials, OAuth client ID, tipo **Web application**.
4. Authorized redirect URIs (adiciona os dois):
   - `https://freenomics-d72n578vmguwvuvn7a9muy.streamlit.app/oauth2callback`
   - `http://localhost:8501/oauth2callback`
5. Copia o Client ID e o Client secret.

## 4. Secrets

Em `.streamlit/secrets.toml` (local) e em Streamlit Cloud, Settings, Secrets:

```toml
SUPABASE_SERVICE_KEY = "COLA_AQUI_A_SERVICE_ROLE_KEY"

[auth]
redirect_uri = "https://freenomics-d72n578vmguwvuvn7a9muy.streamlit.app/oauth2callback"
cookie_secret = "UMA_FRASE_ALEATORIA_LONGA"
client_id = "O_TEU_CLIENT_ID.apps.googleusercontent.com"
client_secret = "O_TEU_CLIENT_SECRET"
server_metadata_url = "https://accounts.google.com/.well-known/openid-configuration"
```

(Localmente, usa `http://localhost:8501/oauth2callback` no `redirect_uri`.)
Para gerar o `cookie_secret`: `python3 -c "import secrets; print(secrets.token_urlsafe(32))"`.

## 5. Publicar

`git push`, reboot da app na Streamlit Cloud (o `requirements.txt` mudou: Authlib e streamlit 1.42 ou superior).

## 6. Ser admin com a tua conta Google

Entra uma vez com Google. Depois, no Supabase, Table Editor, `oauth_profiles`, muda o `plan` da tua linha para `admin`.

## 7. Dar Premium manualmente (sem Stripe) e expiração automática

No Supabase, Table Editor, `oauth_profiles` (Google) ou `profiles` (email/password), na linha da pessoa:

- `plan` = `premium`
- `premium_until` = último dia de acesso, por exemplo `2026-12-31`

No dia seguinte a app trata a pessoa como gratuita, sem precisares de fazer nada. No dia 1 do mês seguinte, quando receberes o pagamento, só atualizas `premium_until` para o novo fim de mês (ex.: `2027-01-31`). A pessoa só vê a mudança quando entra de novo, ou em até 1 minuto se já tiver a app aberta.

Notas: `plan = premium` com `premium_until` vazio não expira nunca. O `admin` nunca expira.

## Notas

- Quem entra com Google e com email/password tem contas separadas, mesmo com o mesmo email.
- O pagamento (Stripe) funciona com os dois tipos de conta; o webhook já trata de ambos.
- Se mudares de domínio no futuro, atualiza o `redirect_uri` nos Secrets e na Google Cloud.
