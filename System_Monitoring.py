#System_Monitoring

#psutil permite acceder a informacion del sistema
import psutil
import datetime

#Aca hacemos que por codigo detecte el uso de CPU y Ram,luego devuelve ambos valores
def get_system_info():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    return cpu, memory.percent

#Esto define cuantos procesos va a analizar y recorrer los procesos activos
def get_top_processes(limit=5):
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            processes.append(proc.info)
        except:
            pass
#Ordena por uso de CPU de mayor a menor
    processes = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)
    return processes[:limit]
#Crea el reporte
def generate_report():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cpu, ram = get_system_info()
    top_procs = get_top_processes()
#crea el reporte en texto
    report = f"""
==== SYSTEM REPORT ====
Time: {now}

CPU Usage: {cpu}%
RAM Usage: {ram}%

Top Processes:
"""
#agrega procesos al reporte
    for p in top_procs:
        report += f"PID: {p['pid']} | Name: {p['name']} | CPU: {p['cpu_percent']}%\n"

    #Alertas en caso de que el CPU tenga alto uso
    if cpu > 90:
        report += "\n⚠️ WARNING: High CPU usage detected!\n"
    if ram > 90:
        report += "\n⚠️ WARNING: High CPU usage detected!\n"
#Reporte  final
    return report
#Guarda el reporte en un archivo
def save_report(report):
    filename = "system_report.txt"
#Abre el archivo en modo ¨append"
    with open(filename, "a") as f:
        f.write(report)
        f.write("\n" + "="*40 + "\n")

    print(f"Report saved to {filename}")
#Punto de entrada
if __name__ == "__main__":
    report = generate_report() #Genera el reporte
    print(report)
    save_report(report) #Guarda el archivo