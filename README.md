# Ataque--DHCP-STARVATION-Gns3

**Estudiante:**  Juan Francisco Burgos Hiciano

**Matrícula:**  2023-1981

**Asignatura:**  Seguridad en Redes

**Fecha:**  01 Junio 2026

**Link del video**: https://youtu.be/cbmR5zGIftU


---

Descripción y Topología del Escenario

El laboratorio fue implementado en GNS3 con el propósito de simular una red corporativa básica y analizar el comportamiento de los protocolos de comunicación dentro de una infraestructura Cisco. La topología está compuesta por un router Cisco (R1) que funciona como gateway de la red, un switch Ethernet que interconecta los dispositivos y un host VPCS (PC1) que representa un usuario final. Además, se incorporó un Cloud VMnet8 para proporcionar conectividad con la red del host físico.


### Detalles de la Topología
* **Segmentación de Red:** Se ha configurado la **VLAN 1**
* **Direccionamiento IP:** Subred `192.168.140.0/24`.
* **Infraestructura:**
    * **Router Cisco c7200**
    * **Switch Cisco IOU L2**
* **Actores:**
    * **Atacante:** Kali Linux (IP `192.168.140.132`).
    * **Víctima:** PC1 / VPCS (IP `192.168.140.120`).

<img width="888" height="650" alt="Image" src="https://github.com/jburgoshiciano-source/DoS-mediante-el-protocolo-CDP-gns3/blob/4bd6302c763df840d1c6a647a1580aacc459e6ab/1111111.png" />

### Tabla de Direccionamiento

| Dispositivo | Dirección IP | Máscara de Subred | Gateway Predeterminado |
| :--- | :--- | :--- | :--- |
| **Router Gateway** | 192.168.140.1 | 255.255.255.0 (/24) | N/A |
| **Kali Linux (Atacante)** | 192.168.140.132 | 255.255.255.0 (/24) | 192.168.140.132 |
| **PC1 (Víctima)** | 192.168.140.120 | 255.255.255.0 (/24) | 192.168.140.1 |
---

 Requisitos Previos y Herramientas

Para la ejecución exitosa de estos scripts, se requiere el siguiente entorno:

* **Sistema Operativo:** Kali Linux o cualquier distribución Linux .
* **Lenguaje:** Python 3.x.
* **Librerías:** `Scapy` (Instalación: `sudo apt install python3-scapy`).

---

 Ataque : DHCP starvation 

 ### Objetivo del Script
El script implementa una simulación de **DHCP Starvation** en un entorno de laboratorio controlado. Su objetivo es generar múltiples solicitudes DHCP utilizando identidades de cliente diferentes para consumir progresivamente las direcciones IP disponibles en el servidor DHCP legítimo. Como resultado, el pool de direcciones puede agotarse, impidiendo que nuevos dispositivos obtengan una configuración de red válida. Esta práctica permite demostrar cómo un atacante podría afectar la disponibilidad de los servicios de red y provocar una denegación de servicio (DoS) contra los clientes que dependen del servidor DHCP para conectarse a la red.


### Parámetros Usados
* **Interfaz:** `eth0`
* **Dirección Destino:** Multicast Cisco 
    * *Capabilities:* Generadas de forma aleatoria para simular distintos tipos de dispositivos de red

---

Medidas de Mitigación
Estas medidas ayudan a garantizar que únicamente el servidor DHCP legítimo pueda asignar configuraciones de red a los clientes, mitigando eficazmente ataques de DHCP Starvation.
```bash
Switch(config)# ip dhcp snooping
Switch(config)# ip dhcp snooping vlan 1

Switch(config)# interface FastEthernet0/1
