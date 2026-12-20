# Fundamentos de segurança

Base de conhecimento usada pela skill `vulnerability-analysis`. Leia quando a conversa envolver segurança da informação.

## Conceitos-chave

| Termo | O que é | Exemplo |
|-------|---------|---------|
| **Vulnerabilidade** | Fraqueza em um sistema, código ou processo que pode ser explorada | Consulta SQL montada juntando texto digitado |
| **Ameaça** | Algo ou alguém que pode explorar a vulnerabilidade | Pessoa mal-intencionada, malware, erro de um usuário |
| **Exploração** | Uso real da vulnerabilidade pela ameaça | Entrar no sistema sem senha |
| **Risco** | Chance de a ameaça explorar a vulnerabilidade, multiplicada pelo dano causado | Alto: falha fácil + dados de clientes expostos |
| **Controle** | Medida que reduz o risco | Consulta parametrizada, firewall, MFA |

Analogia: a vulnerabilidade é a janela sem trava, a ameaça é quem passa pela rua, o risco é a chance de a janela ser aberta somada ao que há dentro da casa.

## Tríade CIA

Os três pilares do que a segurança protege:

- **Confidencialidade:** só quem deve ver, vê. (Vazamento de dados quebra esse pilar.)
- **Integridade:** a informação não é alterada indevidamente. (Alterar um saldo quebra.)
- **Disponibilidade:** o sistema está acessível quando preciso. (Derrubar um site quebra.)

Ao avaliar impacto, pergunte: qual pilar é afetado?

## Impacto, probabilidade e severidade

- **Impacto:** tamanho do dano se a falha for explorada.
- **Probabilidade:** quão fácil e provável é a exploração no contexto real.
- **Severidade:** combinação dos dois. Contexto muda o resultado: falha em laboratório isolado pesa menos que a mesma falha exposta à internet.

## Boas práticas

1. **Privilégio mínimo:** cada usuário ou serviço recebe só o acesso de que precisa.
2. **Nunca confie em entrada externa:** valide e trate tudo que vem de fora; separe dados de comandos (consultas parametrizadas).
3. **Defesa em camadas:** não dependa de um único controle.
4. **Segredos fora do código:** senhas e chaves em variáveis de ambiente ou cofres, nunca no repositório.
5. **Senhas com hash forte e salt**, nunca em texto puro.
6. **Atualização:** mantenha sistema e dependências em dia.
7. **Reduza a superfície de ataque:** feche portas e serviços desnecessários.
8. **Registro e monitoramento:** logs permitem detectar e investigar incidentes.
9. **Teste só o que é seu:** teste de segurança exige autorização; use laboratório próprio.

## Referências para citar (confirmar na fonte oficial)

- OWASP Top 10: categorias de riscos em aplicações web
- CWE: catálogo de tipos de fraqueza de software
- MITRE ATT&CK: catálogo de táticas e técnicas de atacantes

Cite um identificador específico só se tiver certeza; caso contrário, oriente o estudante a consultar o site oficial.
