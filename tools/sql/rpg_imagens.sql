-- Music RPG: imagens que cada perfil coloca em músicas (chave "m:<id do vídeo>") e em temas/grupos (chave "g:<id do grupo>").
-- Mesma regra do resto: tabela fechada (RLS ligado, sem política); acesso só pelas funções abaixo. Perfis são abertos (sem senha).
create table if not exists public.rpg_imagens (
  perfil     text not null references public.rpg_perfis(nome) on delete cascade,
  chave      text not null check (chave ~ '^[mg]:[A-Za-z0-9_:-]{1,60}$'),
  dados      text not null check (char_length(dados) <= 90000 and dados like 'data:image/jpeg;base64,%'),
  x          smallint not null default 50 check (x between 0 and 100),
  y          smallint not null default 50 check (y between 0 and 100),
  atualizado timestamptz not null default now(),
  primary key (perfil, chave)
);
alter table public.rpg_imagens enable row level security;

create or replace function public.rpg_img_listar(p_nome text)
returns table (chave text, dados text, x smallint, y smallint)
language sql security definer set search_path = public as $$
  select i.chave, i.dados, i.x, i.y from public.rpg_imagens i where i.perfil = lower(trim(p_nome)) order by i.atualizado desc limit 80;
$$;

create or replace function public.rpg_img_salvar(p_nome text, p_chave text, p_dados text, p_x int, p_y int)
returns void language plpgsql security definer set search_path = public as $$
declare n int; v_nome text := lower(trim(p_nome));
begin
  if not exists (select 1 from public.rpg_perfis p where p.nome = v_nome) then raise exception 'perfil não existe'; end if;
  select count(*) into n from public.rpg_imagens i where i.perfil = v_nome and i.chave <> p_chave;
  if n >= 80 then raise exception 'limite de 80 imagens por perfil'; end if;
  insert into public.rpg_imagens (perfil, chave, dados, x, y) values (v_nome, p_chave, p_dados, greatest(0, least(100, p_x)), greatest(0, least(100, p_y)))
    on conflict (perfil, chave) do update set dados = excluded.dados, x = excluded.x, y = excluded.y, atualizado = now();
end $$;

create or replace function public.rpg_img_apagar(p_nome text, p_chave text)
returns void language sql security definer set search_path = public as $$
  delete from public.rpg_imagens where perfil = lower(trim(p_nome)) and chave = p_chave;
$$;

revoke all on function public.rpg_img_listar(text), public.rpg_img_salvar(text, text, text, int, int), public.rpg_img_apagar(text, text) from public;
grant execute on function public.rpg_img_listar(text), public.rpg_img_salvar(text, text, text, int, int), public.rpg_img_apagar(text, text) to anon, authenticated;
