# Playbook: Resposta a Movimentação Lateral (N1)

## 1. Triagem (Identificação)
- [ ] Validar se o usuário logado está em escala de trabalho ou férias.
- [ ] Verificar a magnitude da Offense no QRadar (Mag 8+ requer ação imediata).

## 2. Contenção (Ação Imediata)
- [ ] **Bloqueio de Conta:** Desativar usuário no Active Directory imediatamente.
- [ ] **Isolamento de Host:** Isolar o IP de origem (10.0.5.112) via EDR ou VLAN de quarentena.
- [ ] **Reset de Sessões:** Revogar tokens NTLM e Kerberos ativos.

## 3. Coleta de Evidências (Preparação para o N2)
- [ ] Exportar lista de IPs dos 23 hosts impactados.
- [ ] Capturar log bruto do evento 4624 (confirmar KeyLength 0).
- [ ] Screenshot da Offense no Analyst Workflow do QRadar.

## 4. Escalonamento
- **Tempo Limite (SLA):** 15 minutos.
- **Responsável:** Time de Resposta a Incidentes (CSIRT/N2).