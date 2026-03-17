# Detecção de Movimentação Lateral com IBM QRadar

**Cenário:** Fintech de Médio Porte (São Paulo/SP)  
**Tecnologia:** IBM QRadar SIEM 7.5.0 (Analyst Workflow UI)  
**Severidade:** Magnitude 8/10 (Crítico)  
**Técnica:** Pass-the-Hash (MITRE ATT&CK T1550.002)

---

## O Incidente (Cenário Real):
Na sexta-feira, às **23h47**, o QRadar gerou uma **Offense** automática de magnitude crítica. 
Um servidor Windows no segmento financeiro realizou conexões SMB para 23 hosts em menos de 10 minutos usando credenciais do usuário `joao_ti`. 

**Anomalia detectada:** O usuário em questão está em período de férias e não deveria haver atividade em sua conta fora do horário comercial.

## Análise Técnica e Forense
A investigação confirmou um ataque de **Pass-the-Hash**. O invasor não possuía a senha em texto claro, mas utilizou o hash NTLM capturado da memória para se autenticar na rede.

### Indicadores de Comprometimento (IoCs):
* **EventID:** 4624 (Logon bem-sucedido).
* **Logon Type:** 3 (Network) - Comum em acessos remotos via SMB.
* **Processo de Logon:** `NtLmSsp`.
* **KeyLength:** `0` (Um dos principais indícios de que o Hash foi utilizado em vez da senha original).

## Stack Tecnológica (IBM App Exchange)
Para elevar a maturidade deste SOC, foram implementadas as seguintes extensões:
* **Analyst Workflow UI:** Interface moderna em *Dark Mode* para triagem rápida.
* **IBM QRadar Content Pack for Windows:** Conjunto de regras de correlação específicas para Microsoft.
* **Investigation Assistant:** Auxílio de IA na tomada de decisão rápida.

## Estrutura do Repositório
* `/logs`: Contém o evento bruto em JSON e queries AQL.
* `/img`: Prints da interface do QRadar (Lab IBM).
* `PLAYBOOK-QRADAR.md`: Procedimento Padrão para resposta ao incidente.
* `simulador_qradar.py`: Script Python que demonstra a lógica de correlação.

## Mapeamento MITRE ATT&CK
| Tática | Técnica | ID |
| **Lateral Movement** | Remote Services: SMB | T1021.002 |
| **Lateral Movement** | Pass the Hash | T1550.002 |

---
**Desenvolvido por:** Lourrane Xavier  
*Análise e Desenvolvimento de Sistemas | Cybersecurity*