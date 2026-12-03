-- Music RPG: perfis sem senha, estado salvo no Supabase "oneshot-cartas".
-- Projeto Supabase: oneshot-cartas (decisão de 30/11/2026). Perfis abertos: qualquer pessoa vê a lista e escolhe um.
-- Padrão do projeto: tabela fechada (RLS ligado, sem política) e acesso só pelas funções abaixo.

create table if not exists public.rpg_perfis (
  nome       text primary key check (nome ~ '^[a-z0-9_-]{2,24}$'),          -- identificador (minúsculas, sem espaço)
  exibicao   text not null check (char_length(exibicao) between 1 and 40),   -- nome como aparece na tela
  estado     jsonb not null default '{}'::jsonb check (pg_column_size(estado) <= 200000),
  criado     timestamptz not null default now(),
  atualizado timestamptz not null default now()
);
alter table public.rpg_perfis enable row level security;   -- sem política: ninguém lê nem escreve direto

-- Entrar: cria o perfil se não existir e devolve o estado salvo.
create or replace function public.rpg_perfil_entrar(p_nome text, p_exibicao text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.rpg_perfis;
begin
  p_nome := lower(trim(p_nome));
  if p_nome !~ '^[a-z0-9_-]{2,24}$' then raise exception 'nome inválido'; end if;
  insert into public.rpg_perfis (nome, exibicao) values (p_nome, left(coalesce(nullif(trim(p_exibicao), ''), p_nome), 40))
    on conflict (nome) do nothing;
  select * into r from public.rpg_perfis where nome = p_nome;
  return jsonb_build_object('nome', r.nome, 'exibicao', r.exibicao, 'estado', r.estado, 'atualizado', r.atualizado);
end $$;

-- Salvar: troca o estado inteiro do perfil e devolve a hora do servidor.
create or replace function public.rpg_perfil_salvar(p_nome text, p_estado jsonb)
returns timestamptz language plpgsql security definer set search_path = public as $$
declare t timestamptz;
begin
  if jsonb_typeof(p_estado) <> 'object' then raise exception 'estado inválido'; end if;
  update public.rpg_perfis set estado = p_estado, atualizado = now()
    where nome = lower(trim(p_nome)) returning atualizado into t;
  if t is null then raise exception 'perfil não existe'; end if;
  return t;
end $$;

-- Listar: perfis para a tela de escolha, com o cartão (cor, fundo, lema) e a foto, mas sem o resto do estado.
drop function if exists public.rpg_perfis_listar();
create function public.rpg_perfis_listar()
returns table (nome text, exibicao text, atualizado timestamptz, cartao jsonb, avatar text)
language sql security definer set search_path = public as $$
  select nome, exibicao, atualizado,
         case when jsonb_typeof(estado->'cartao') = 'object' then estado->'cartao' else null end,
         case when jsonb_typeof(estado->'avatar') = 'string' then estado->>'avatar' else null end
  from public.rpg_perfis order by atualizado desc limit 60;
$$;

revoke all on function public.rpg_perfil_entrar(text, text), public.rpg_perfil_salvar(text, jsonb), public.rpg_perfis_listar() from public;
grant execute on function public.rpg_perfil_entrar(text, text), public.rpg_perfil_salvar(text, jsonb), public.rpg_perfis_listar() to anon, authenticated;
