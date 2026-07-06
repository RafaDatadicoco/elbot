# Ata de Reunião — Alinhamento ChatBots & Roadmap

**Data:** Junho 2026  
**Participantes:**
- **Daniel** — Cliente / dono do projeto (3 marcas: Hello Residency, Primero Salud, DKV)
- **Luis** — Desenvolvedor principal (ChatPlug / automações N8N / Make)
- **Rafa** — Colaborador técnico (frontend / design / GitHub)

---

## Contexto

Reunião de alinhamento pós-transição de plataforma. O cliente (Daniel) opera três marcas distintas, cada uma com seu próprio chatbot de WhatsApp. Houve um período de instabilidade em junho (ajustes de escopo, mudanças de contrato), mas a estrutura final foi definida nesta reunião.

Daniel sofreu um acidente de moto na semana anterior, mas está bem — sem fraturas.

Luis estará **em Portugal a partir de amanhã por ~1 semana** (off parcial).

---

## Estado Atual dos Chatbots

### Bot 1 — Hello Residency (Health Insurance)
- **Plataforma:** ChatPlug (nova plataforma)
- **Status:** Criado ✅ — número de WhatsApp ainda NÃO conectado
- **Número correto:** conectado no Meta Business de Hello Residency
- **Ação pendente:** desconectar do UChat e reconectar no ChatPlug

### Bot 2 — Primero Salud
- **Plataforma:** ChatPlug (nova plataforma)
- **Status:** Criado ✅ — número conectado no UChat (correto)
- **Ação pendente:** desconectar do UChat e reconectar no ChatPlug

### Bot 3 — DKV (Extranjería)
- **Plataforma atual:** Vapi (voice bot)
- **Status:** Em produção com leads integrados via Make → Google Sheets
- **Ação pendente:** converter de voice bot para chatbot WhatsApp no N8N
- **Número:** já comprado e conectado ao Vapi — verificar se pode ser reutilizado para WhatsApp

### Bot descartado — Hello Residency Extranjería (UChat)
- **Status:** A ser desativado
- **Ação pendente:** exportar/copiar o fluxo para Google Doc ou Word **antes** de desativar (preservação para uso futuro)

---

## Decisões Tomadas

1. **Modelo de cobrança:** a partir do próximo mês, Luis entra no mensual com **50% dos 3 bots ativos**
2. **UChat será cancelado** assim que os bots estiverem migrados para ChatPlug
3. **Três números de WhatsApp separados** (um por marca) — justificativa: logos/identidade visual distintos por marca
4. **N8N mantido** para automações — não há necessidade de escalar por ora
5. **Acesso ao Make:** Daniel vai dar acesso a Luis e indicar quais automações são relevantes
6. **Acesso ao Meta Business** (ambos os BM de Hello Residency e Primero Salud) será concedido a Luis via e-mail `ferbrazao@gmail.com`
7. **Acesso ao Vapi** (bot DKV) será concedido a Luis
8. **ChatPlug — gestão de acesso por bot:** um convite deve dar acesso apenas ao bot correspondente (não a todos); isso ainda precisa ser verificado/corrigido — atualmente Luis vê apenas um bot (problema de permissões)

---

## Roadmap de Próximas Tarefas

### Prioridade Alta — Esta Semana (Luis)

| # | Tarefa | Detalhes |
|---|--------|----------|
| 1 | Corrigir dropdown de seleção de bots no ChatPlug | Luis vê apenas um bot; investigar permissões de equipe |
| 2 | Conectar Bot Hello Residency ao número correto | Desconectar do UChat → conectar no ChatPlug |
| 3 | Conectar Bot Primero Salud ao número correto | Desconectar do UChat → conectar no ChatPlug |
| 4 | Validar sistema de permissões por bot no ChatPlug | Garantir que cada usuário veja apenas o bot ao qual foi convidado |

### Prioridade Média — Próximas 2 Semanas

| # | Tarefa | Detalhes |
|---|--------|----------|
| 5 | Exportar fluxo do bot Hello Residency Extranjería (UChat) | Salvar em Google Doc ou Word antes de desativar |
| 6 | Desativar bot Hello Residency Extranjería no UChat | Após exportação do fluxo |
| 7 | Converter bot DKV de Vapi para chatbot WhatsApp no N8N | Reaproveitar fluxo existente no Vapi |
| 8 | Verificar se número do Vapi (DKV) pode ser usado no WhatsApp | Confirmar com Meta |
| 9 | Adaptar automação Make (DKV) | Trocar registro em Google Sheets por envio de mensagem WhatsApp via template → continuar fluxo do bot |

### Colaboração Luis + Rafa — Semana que Vem

| # | Tarefa | Detalhes |
|---|--------|----------|
| 10 | Call técnica Luis ↔ Rafa | Luis explica arquitetura do projeto (Claude Code + GitHub + Supabase); Rafa entende o fluxo para poder contribuir |
| 11 | Rafa: explorar repositório no GitHub | Baixar arquivos localmente e se familiarizar com a estrutura enquanto Luis está em Portugal |
| 12 | Definir divisão de responsabilidades | Luis: lógica de fluxo e automações; Rafa: UI/UX, frontend, ajustes visuais |

---

## Acessos a Conceder (Daniel → Luis)

- [ ] Meta Business — Hello Residency (Health Insurance)
- [ ] Meta Business — Primero Salud (Hello Salud)
- [ ] Make — acesso com indicação das automações relevantes
- [ ] Vapi — bot DKV

---

## Observações Técnicas

- **ChatPlug** (nova plataforma) substitui UChat como hub central dos chatbots
- **Fluxos** estão no N8N (Hello Residency e Primero Salud)
- **Make** gerencia automações de entrada de leads (principalmente DKV via Facebook Lead Ads → Google Sheets)
- Futuramente: ao receber um lead, o sistema enviará um **message template** de WhatsApp e o bot dará continuidade à conversa automaticamente
- **Orquestrador único** foi discutido como alternativa a 3 números, mas descartado por razões de identidade de marca

---

*Próxima reunião: semana de 6 de julho (após retorno de Luis de Portugal) — foco na call técnica com Rafa.*
