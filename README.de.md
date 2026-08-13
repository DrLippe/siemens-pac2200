# Siemens PAC2200 – Home Assistant Integration

[English](README.md) | [Deutsch](README.de.md)

[![Home Assistant öffnen und dieses Repository zu HACS hinzufügen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DrLippe&repository=siemens-pac2200&category=Integration)

[![HACS](https://img.shields.io/badge/HACS-Custom-orange.svg?style=for-the-badge&logo=homeassistantcommunitystore&logoColor=white)](https://hacs.xyz/)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-Custom%20Integration-blue.svg?style=for-the-badge&logo=homeassistant&logoColor=white)](https://www.home-assistant.io/)

Eine benutzerdefinierte Home-Assistant-Integration für das **Siemens SENTRON PAC2200** Energiemessgerät über **Modbus TCP**.

Die Integration stellt die Messwerte des PAC2200 als Home-Assistant-Sensoren bereit und unterstützt eine konfigurierbare Abfrage sowie deutsche und englische Übersetzungen.

## Funktionen

| Messgröße | HA-Plattform | Einheit | Beschreibung |
|---|---|---|---|
| **Spannung L-N** | `sensor` | V | Phasenspannungen VL1-N, VL2-N, VL3-N |
| **Spannung L-L** | `sensor` | V | Außenleiterspannungen VL1-L2, VL2-L3, VL3-L1 |
| **Strom** | `sensor` | A | Ströme der Phasen L1, L2 und L3 |
| **Wirkleistung** | `sensor` | W | Wirkleistung je Phase und Gesamtwirkleistung |
| **Blindleistung** | `sensor` | var | Blindleistung je Phase und Gesamtblindleistung |
| **Scheinleistung** | `sensor` | VA | Scheinleistung je Phase und Gesamtscheinleistung |
| **Leistungsfaktor** | `sensor` | – | Leistungsfaktor je Phase und Gesamtleistungsfaktor |
| **Frequenz** | `sensor` | Hz | Netzfrequenz |
| **Mittlere Spannung** | `sensor` | V | Mittlere L-N- und L-L-Spannung |
| **Mittlerer Strom** | `sensor` | A | Mittlerer Strom über alle Phasen |

Die Integration stellt derzeit insgesamt **29 Sensoren** bereit.

Abfrageintervall und Verbindungsverzögerung können in Home Assistant konfiguriert werden.

## Voraussetzungen

- Home Assistant
- Siemens SENTRON **PAC2200**
- Aktiviertes Modbus TCP am PAC2200
- Netzwerkzugriff von Home Assistant auf das PAC2200
- Standard-Port für Modbus TCP: `502`

Die Integration verwendet die von Home Assistant bereitgestellte `pymodbus`-Version.

## Installation über HACS

### Installation mit einem Klick

Auf den folgenden Button klicken:

[![Home Assistant öffnen und dieses Repository zu HACS hinzufügen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DrLippe&repository=siemens-pac2200&category=Integration)

Anschließend **Siemens Sentron PAC2200** über HACS installieren und Home Assistant neu starten.

### Manuelle Installation über HACS

1. **HACS** öffnen
2. Zu **Integrationen** wechseln
3. Das Menü oben rechts öffnen
4. **Benutzerdefinierte Repositories** auswählen
5. Folgendes Repository hinzufügen:

   `https://github.com/DrLippe/siemens-pac2200`

6. Als Kategorie **Integration** auswählen
7. Nach **Siemens Sentron PAC2200** suchen
8. Integration installieren
9. Home Assistant neu starten

## Konfiguration

Nach der Installation und dem Neustart:

1. **Einstellungen** öffnen
2. Zu **Geräte & Dienste** wechseln
3. **Integration hinzufügen** auswählen
4. Nach **Siemens Sentron PAC2200** suchen
5. Verbindungsdaten des PAC2200 eingeben

### Konfigurationsoptionen

| Einstellung | Standard | Bereich | Beschreibung |
|---|---:|---:|---|
| IP-Adresse | – | – | IP-Adresse oder Hostname des PAC2200 |
| Modbus-Port | `502` | 1–65535 | Modbus-TCP-Port |
| Slave-ID | `1` | 1–247 | Modbus-Geräte-/Slave-ID |
| Verbindungsverzögerung | `2 s` | 0–30 s | Wartezeit nach dem Verbindungsaufbau |
| Scanintervall | `10 s` | 5–3600 s | Intervall zwischen den Messwertabfragen |

Die Verbindungsverzögerung und das Scanintervall können später über **Konfigurieren** auf der Integrationskarte geändert werden.

## Sensoren

Folgende Sensoren werden derzeit bereitgestellt:

### Spannung

- Spannung L1-N
- Spannung L2-N
- Spannung L3-N
- Spannung L1-L2
- Spannung L2-L3
- Spannung L3-L1
- Mittlere Spannung L-N
- Mittlere Spannung L-L

### Strom

- Strom L1
- Strom L2
- Strom L3
- Durchschnittsstrom

### Wirkleistung

- Wirkleistung L1
- Wirkleistung L2
- Wirkleistung L3
- Gesamtwirkleistung

### Blindleistung

- Blindleistung L1
- Blindleistung L2
- Blindleistung L3
- Gesamtblindleistung

### Scheinleistung

- Scheinleistung L1
- Scheinleistung L2
- Scheinleistung L3
- Gesamtscheinleistung

### Leistungsfaktor

- Leistungsfaktor L1
- Leistungsfaktor L2
- Leistungsfaktor L3
- Gesamtleistungsfaktor

### Weitere Messwerte

- Frequenz

## Modbus-Register

Die Integration liest **Holding Register** des PAC2200.

Die Messwerte werden jeweils als **32-Bit-Gleitkommazahl** aus zwei 16-Bit-Registern dekodiert.

| Sensor | Adresse | Einheit | Home-Assistant-Geräteklasse |
|---|---:|---|---|
| Spannung VL1-N | 1 | V | `voltage` |
| Spannung VL2-N | 3 | V | `voltage` |
| Spannung VL3-N | 5 | V | `voltage` |
| Spannung VL1-L2 | 7 | V | `voltage` |
| Spannung VL2-L3 | 9 | V | `voltage` |
| Spannung VL3-L1 | 11 | V | `voltage` |
| Strom L1 | 13 | A | `current` |
| Strom L2 | 15 | A | `current` |
| Strom L3 | 17 | A | `current` |
| Scheinleistung L1 | 19 | VA | `apparent_power` |
| Scheinleistung L2 | 21 | VA | `apparent_power` |
| Scheinleistung L3 | 23 | VA | `apparent_power` |
| Wirkleistung L1 | 25 | W | `power` |
| Wirkleistung L2 | 27 | W | `power` |
| Wirkleistung L3 | 29 | W | `power` |
| Blindleistung L1 | 31 | var | `reactive_power` |
| Blindleistung L2 | 33 | var | `reactive_power` |
| Blindleistung L3 | 35 | var | `reactive_power` |
| Leistungsfaktor L1 | 37 | – | `power_factor` |
| Leistungsfaktor L2 | 39 | – | `power_factor` |
| Leistungsfaktor L3 | 41 | – | `power_factor` |
| Frequenz | 55 | Hz | `frequency` |
| Mittlere Spannung L-N | 57 | V | `voltage` |
| Mittlere Spannung L-L | 59 | V | `voltage` |
| Durchschnittsstrom | 61 | A | `current` |
| Gesamtscheinleistung | 63 | VA | `apparent_power` |
| Gesamtwirkleistung | 65 | W | `power` |
| Gesamtblindleistung | 67 | var | `reactive_power` |
| Gesamtleistungsfaktor | 69 | – | `power_factor` |

## Modbus-Konfiguration des PAC2200

Vor der Einrichtung der Integration sollte das PAC2200 entsprechend konfiguriert werden:

1. **Modbus TCP** am PAC2200 aktivieren
2. IP-Adresse des Geräts konfigurieren bzw. notieren
3. Modbus-TCP-Port notieren
   - Standard: `502`
4. Modbus-Slave-/Geräte-ID konfigurieren bzw. notieren
   - Standard: `1`
5. Sicherstellen, dass Home Assistant das PAC2200 über das Netzwerk erreichen kann

## Fehlerbehebung

### Verbindung zum PAC2200 nicht möglich

Folgende Punkte prüfen:

- IP-Adresse des PAC2200
- Modbus-TCP-Port
- Slave-ID
- Firewall-Regeln
- VLAN- bzw. Routing-Einstellungen
- Modbus TCP am PAC2200 aktiviert

### Sensoren sind nicht verfügbar

Das Home-Assistant-Protokoll auf Meldungen von

`custom_components.siemens_pac2200`

und

`pymodbus`

prüfen.

Außerdem prüfen, ob ein anderer Modbus-Client die Kommunikation mit dem Gerät beeinträchtigt.

## Sprachen

Die Integration enthält derzeit:

- Deutsch
- Englisch

Home Assistant wählt die passende Übersetzung automatisch anhand der Sprache des jeweiligen Benutzers aus.

## Fehler und Funktionswünsche

Fehlerberichte und Funktionswünsche bitte über den GitHub-Issue-Tracker melden:

https://github.com/DrLippe/siemens-pac2200/issues

Bei einem Fehlerbericht möglichst folgende Informationen angeben:

- Home-Assistant-Version
- Version der Integration
- Konfiguration des PAC2200
- relevante Meldungen aus dem Home-Assistant-Protokoll

## Danksagung

Ursprüngliches Projekt:

**Andries Muylaert**  
https://github.com/AndriesMuylaert/siemens-pac2200

Weiterentwicklung und Pflege:

**DrLippe**  
https://github.com/DrLippe/siemens-pac2200

## Lizenz

Dieses Projekt steht unter der **MIT-Lizenz**.

Weitere Informationen befinden sich in der Datei [LICENSE](LICENSE).
