import time
import sys


def carregar_simulacao(mensagem):
    print(f"[*] {mensagem}", end="")
    for _ in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    print("\n")


def executar_soc_simulador():
    print("="*60)
    print("      IBM QRADAR SIEM - SIMULADOR DE CORRELAÇÃO (SOC N1)      ")
    print("="*60)

    carregar_simulacao("Iniciando motor de correlação Ariel")
    carregar_simulacao("Coletando logs do WinServer-Finance01 via Syslog")

    # Simulação de eventos brutos (Logs)
    logs_suspeitos = [
        {"timestamp": "23:47:01", "origem": "10.0.5.112",
            "destino": "SRV-FIN-01", "status": "Success"},
        {"timestamp": "23:47:15", "origem": "10.0.5.112",
            "destino": "SRV-FIN-02", "status": "Success"},
        {"timestamp": "23:47:30", "origem": "10.0.5.112",
            "destino": "DB-PROD-01", "status": "Success"},
        {"timestamp": "23:48:05", "origem": "10.0.5.112",
            "destino": "BACKUP-OFFSITE", "status": "Success"},
    ]

    print(f"🔍 [MONITOR] Eventos detectados no usuário: 'joao_ti_ferias'")
    time.sleep(1)

    for log in logs_suspeitos:
        print(
            f"   > [{log['timestamp']}] Conexão SMB de {log['origem']} para {log['destino']} | Status: {log['status']}")
        time.sleep(0.4)

    print("\n" + "!"*60)
    print("🚨 [ALERTA] OFFENSE GERADA: #1042")
    print("🚨 TIPO: Lateral Movement Detected (T1021.002)")
    print("🚨 MAGNITUDE: 8.0 (Crítica)")
    print("🚨 DESCRIÇÃO: Usuário acessou 4 servidores financeiros em < 2 min.")
    print("!"*60 + "\n")

    time.sleep(1)
    print("🛡️ [RESPOSTA AUTOMÁTICA] n8n Workflow disparado: Bloqueio de conta no AD solicitado.")
    print("🛡️ [RESPOSTA AUTOMÁTICA] Host 10.0.5.112 isolado via EDR.")
    print("\n" + "="*60)
    print("SIMULAÇÃO CONCLUÍDA - REGISTRE ESTE INCIDENTE NO PLAYBOOK")
    print("="*60)


if __name__ == "__main__":
    try:
        executar_soc_simulador()
    except KeyboardInterrupt:
        print("\nSimulação interrompida pelo analista.")
        sys.exit()
