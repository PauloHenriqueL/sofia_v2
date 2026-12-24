# Resultados do acompanhamento (`terapia_resultados`)

As notas e respostas dos pacientes, uma linha por conversa, para os relatórios (decisão 44). Cada
dado é gravado quando a resposta chega: quem para no meio deixa o que já respondeu, e coluna vazia
quer dizer "não perguntado" ou "não respondeu". A Sofia não lê esta tabela.

A linha não tem nome, telefone nem texto livre. Quando a conversa é apagada, ela fica sem o
`conversa_id` (LGPD, Q20 e Q21); a de teste é apagada junto. Quem pede para apagar só o que contou nas
perguntas do começo (Q22) tem as notas em dois lugares: no estado da conversa e aqui, em
`nota_geral_antes` e `nota_problema_antes`.

**A nota geral melhora SUBINDO; a do problema melhora DESCENDO.** Todas vão de 1 a 10.

| Coluna | O que é |
|---|---|
| `conversa_id` | A conversa, enquanto ela existe |
| `teste` | Simulador ou número de teste: sempre fora dos relatórios (`where not teste`) |
| `criado_em`, `atualizado_em` | Quando a linha nasceu e mudou pela última vez |
| `clinica` | `allos` ou `escola`; vazia para quem não escolheu e para quem vem por parceiro |
| `faixa` | `200` ou `150` na faixa de valor; vazia no valor cheio |
| `parceiro` | O nome do arquivo da ficha (`profectum`); vazia para quem não vem por parceiro |
| `descoberta_em` | O dia das perguntas do começo |
| `nota_geral_antes` | Como a pessoa está (melhora subindo) |
| `nota_problema_antes` | O quanto o problema afeta a vida dela (melhora descendo) |
| `primeira_sessao_em` | O dia em que a primeira sessão aconteceu |
| `terapeuta_primeira_sessao` | Quem atendeu a primeira sessão (id no Hamilton) |
| `teve_problema` | Houve algum problema no processo até a primeira sessão |
| `decisao_terapeuta` | `continuar` ou `trocar`, depois da primeira sessão |
| `nps` | O quanto recomenda a Allos; só parceiros |
| `sessenta_em` | O dia do contato dos 60 dias |
| `terapeuta_sessenta` | Quem atendia a pessoa nesse dia (id no Hamilton) |
| `situacao` | `em_atendimento`, `parou` ou `nao_comecou`, nesse dia |
| `nota_geral_depois`, `nota_problema_depois` | As mesmas perguntas do começo, aos 60 dias |
| `outro_problema_antes`, `outro_problema_depois` | Quando o mais importante passou a ser outra coisa: quanto ela afetava antes e quanto afeta agora, as duas respondidas aos 60 dias (melhora descendo) |
| `melhorou` | Todas as notas comparadas melhoraram (com outra coisa mais importante, vale a nota dela no lugar da do problema). Vazia para quem não chegou ao fim do contato ou não deu nota para comparar |
| `terapia_fora` | Quem parou ou não começou na Allos faz terapia em outro lugar |
| `motivo_saida` | `terapeuta`, `valor`, `horario`, `ja_estava_melhor`, `outro` ou `nao_disse` |
| `resposta_contato` | `sem_interesse` (tocou em [Prefiro não]) ou `nao_saiu` (a mensagem dos 60 dias ainda não pôde sair) |

## Consultas

Troque as datas do período. Médias antes e depois, por clínica, de quem respondeu às duas vezes:

```sql
select clinica,
       count(*) filter (where nota_geral_antes is not null and nota_geral_depois is not null) as pessoas_geral,
       round(avg(nota_geral_antes) filter (where nota_geral_depois is not null), 1) as geral_antes,
       round(avg(nota_geral_depois) filter (where nota_geral_antes is not null), 1) as geral_depois,
       count(*) filter (where nota_problema_antes is not null and nota_problema_depois is not null) as pessoas_problema,
       round(avg(nota_problema_antes) filter (where nota_problema_depois is not null), 1) as problema_antes,
       round(avg(nota_problema_depois) filter (where nota_problema_antes is not null), 1) as problema_depois
from terapia_resultados
where not teste and sessenta_em between '2027-01-01' and '2027-03-31'
group by clinica;
```

Quantos melhoraram, entre quem terminou o contato e deu notas para comparar:

```sql
select count(*) as pessoas, count(*) filter (where melhorou) as melhoraram
from terapia_resultados
where not teste and melhorou is not null
  and sessenta_em between '2027-01-01' and '2027-03-31';
```

Motivos de saída:

```sql
select motivo_saida, count(*) as pessoas
from terapia_resultados
where not teste and motivo_saida is not null
  and sessenta_em between '2027-01-01' and '2027-03-31'
group by motivo_saida order by pessoas desc;
```

Por parceiro. **Item com menos de 5 pessoas sai só com a contagem, sem média**
(`regras/fluxos/parceiros/relatorio.md`), e a consulta já deixa essa média vazia. Ao parceiro nunca
vão datas de uma pessoa, quem atende nem motivo de saída.

```sql
with r as (
  select parceiro, nps,
         case when nota_geral_depois is not null then nota_geral_antes end as geral_antes,
         case when nota_geral_antes is not null then nota_geral_depois end as geral_depois,
         case when nota_problema_depois is not null then nota_problema_antes end as problema_antes,
         case when nota_problema_antes is not null then nota_problema_depois end as problema_depois
  from terapia_resultados
  where not teste and parceiro is not null
    and primeira_sessao_em between '2027-01-01' and '2027-03-31'
)
select parceiro,
       count(nps) as respostas_nps,
       case when count(nps) >= 5 then round(avg(nps), 1) end as nps,
       count(geral_antes) as pessoas_geral,
       case when count(geral_antes) >= 5 then round(avg(geral_antes), 1) end as geral_antes,
       case when count(geral_antes) >= 5 then round(avg(geral_depois), 1) end as geral_depois,
       count(problema_antes) as pessoas_problema,
       case when count(problema_antes) >= 5 then round(avg(problema_antes), 1) end as problema_antes,
       case when count(problema_antes) >= 5 then round(avg(problema_depois), 1) end as problema_depois
from r group by parceiro;
```
