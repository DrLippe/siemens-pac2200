# Siemens PAC2200 – Home Assistant Integration

[English](README.md) | [Deutsch](README.de.md)

[![Open your Home Assistant instance and add this repository to HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DrLippe&repository=siemens-pac2200&category=Integration)

[![HACS](https://img.shields.io/badge/HACS-Custom-orange.svg?style=for-the-badge&logo=homeassistantcommunitystore&logoColor=white)](https://hacs.xyz/)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-Custom%20Integration-blue.svg?style=for-the-badge&logo=homeassistant&logoColor=white)](https://www.home-assistant.io/)

A custom Home Assistant integration for the **Siemens SENTRON PAC2200** power meter using **Modbus TCP**.

The integration provides configurable polling, Home Assistant sensor entities and English/German translations.

## Features

| Measurement | HA Platform | Unit | Description |
|---|---|---|---|
| **Voltage L-N** | `sensor` | V | Per-phase voltages VL1-N, VL2-N, VL3-N |
| **Voltage L-L** | `sensor` | V | Line-to-line voltages VL1-L2, VL2-L3, VL3-L1 |
| **Current** | `sensor` | A | Per-phase currents L1, L2, L3 |
| **Active Power** | `sensor` | W | Per-phase and total active power |
| **Reactive Power** | `sensor` | var | Per-phase and total reactive power |
| **Apparent Power** | `sensor` | VA | Per-phase and total apparent power |
| **Power Factor** | `sensor` | – | Per-phase and total power factor |
| **Frequency** | `sensor` | Hz | Grid frequency |
| **Average Voltage** | `sensor` | V | Average L-N and L-L voltages |
| **Average Current** | `sensor` | A | Average current across all phases |

The integration currently creates **29 sensor entities**.

The polling interval and connection delay can be configured from Home Assistant.

## Requirements

- Home Assistant
- Siemens SENTRON **PAC2200**
- Modbus TCP enabled on the PAC2200
- Network access from Home Assistant to the PAC2200
- Default Modbus TCP port: `502`

The integration uses the `pymodbus` version provided by Home Assistant's Modbus integration.

## Installation via HACS

### One-click installation

Click the button below:

[![Open your Home Assistant instance and add this repository to HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DrLippe&repository=siemens-pac2200&category=Integration)

Then install **Siemens Sentron PAC2200** from HACS and restart Home Assistant.

### Manual HACS installation

1. Open **HACS**
2. Go to **Integrations**
3. Open the menu in the upper-right corner
4. Select **Custom repositories**
5. Add:

   `https://github.com/DrLippe/siemens-pac2200`

6. Select **Integration** as category
7. Search for **Siemens Sentron PAC2200**
8. Install the integration
9. Restart Home Assistant

## Configuration

After installation and restart:

1. Open **Settings**
2. Go to **Devices & services**
3. Select **Add integration**
4. Search for **Siemens Sentron PAC2200**
5. Enter the connection details of your PAC2200

### Configuration options

| Setting | Default | Range | Description |
|---|---:|---:|---|
| IP address | – | – | IP address or hostname of the PAC2200 |
| Modbus port | `502` | 1–65535 | Modbus TCP port |
| Slave ID | `1` | 1–247 | Modbus device/slave ID |
| Connection delay | `2 s` | 0–30 s | Delay after opening the connection |
| Scan interval | `10 s` | 5–3600 s | Sensor polling interval |

The connection delay and scan interval can later be changed using **Configure** on the integration card.

## Sensors

The following sensors are currently exposed:

### Voltage

- Voltage L1-N
- Voltage L2-N
- Voltage L3-N
- Voltage L1-L2
- Voltage L2-L3
- Voltage L3-L1
- Average voltage L-N
- Average voltage L-L

### Current

- Current L1
- Current L2
- Current L3
- Average current

### Active power

- Active power L1
- Active power L2
- Active power L3
- Total active power

### Reactive power

- Reactive power L1
- Reactive power L2
- Reactive power L3
- Total reactive power

### Apparent power

- Apparent power L1
- Apparent power L2
- Apparent power L3
- Total apparent power

### Power factor

- Power factor L1
- Power factor L2
- Power factor L3
- Total power factor

### Other

- Frequency

## Modbus Register Map

The integration reads **Holding Registers** from the PAC2200.

Values are decoded as **32-bit floating-point values** using two 16-bit registers per measurement.

| Sensor | Address | Unit | Home Assistant Device Class |
|---|---:|---|---|
| Voltage VL1-N | 1 | V | `voltage` |
| Voltage VL2-N | 3 | V | `voltage` |
| Voltage VL3-N | 5 | V | `voltage` |
| Voltage VL1-L2 | 7 | V | `voltage` |
| Voltage VL2-L3 | 9 | V | `voltage` |
| Voltage VL3-L1 | 11 | V | `voltage` |
| Current L1 | 13 | A | `current` |
| Current L2 | 15 | A | `current` |
| Current L3 | 17 | A | `current` |
| Apparent Power L1 | 19 | VA | `apparent_power` |
| Apparent Power L2 | 21 | VA | `apparent_power` |
| Apparent Power L3 | 23 | VA | `apparent_power` |
| Active Power L1 | 25 | W | `power` |
| Active Power L2 | 27 | W | `power` |
| Active Power L3 | 29 | W | `power` |
| Reactive Power L1 | 31 | var | `reactive_power` |
| Reactive Power L2 | 33 | var | `reactive_power` |
| Reactive Power L3 | 35 | var | `reactive_power` |
| Power Factor L1 | 37 | – | `power_factor` |
| Power Factor L2 | 39 | – | `power_factor` |
| Power Factor L3 | 41 | – | `power_factor` |
| Frequency | 55 | Hz | `frequency` |
| Average Voltage L-N | 57 | V | `voltage` |
| Average Voltage L-L | 59 | V | `voltage` |
| Average Current | 61 | A | `current` |
| Total Apparent Power | 63 | VA | `apparent_power` |
| Total Active Power | 65 | W | `power` |
| Total Reactive Power | 67 | var | `reactive_power` |
| Total Power Factor | 69 | – | `power_factor` |

## PAC2200 Modbus Setup

Before installing the integration, configure the PAC2200:

1. Enable **Modbus TCP** on the PAC2200
2. Configure or note the device IP address
3. Note the Modbus TCP port
   - default: `502`
4. Configure or note the Modbus slave/device ID
   - default: `1`
5. Make sure Home Assistant can reach the PAC2200 over the network

## Troubleshooting

### Integration cannot connect

Check:

- PAC2200 IP address
- Modbus TCP port
- Slave ID
- Firewall rules
- VLAN/firewall routing
- Whether Modbus TCP is enabled on the PAC2200

### Sensors are unavailable

Check the Home Assistant log for messages from:

`custom_components.siemens_pac2200`

and:

`pymodbus`

Also verify that another Modbus client is not preventing communication with the device.

## Languages

The integration currently includes:

- English
- German

Home Assistant automatically selects the appropriate translation based on the user's language.

## Issues and Feature Requests

Please use the GitHub issue tracker for bugs and feature requests:

https://github.com/DrLippe/siemens-pac2200/issues

When reporting a problem, please include:

- Home Assistant version
- Integration version
- PAC2200 configuration
- Relevant Home Assistant log messages

## Credits

Original project:

**Andries Muylaert**  
https://github.com/AndriesMuylaert/siemens-pac2200

Further development and maintenance:

**DrLippe**  
https://github.com/DrLippe/siemens-pac2200

## License

This project is licensed under the **MIT License**.

See [LICENSE](LICENSE) for details.
