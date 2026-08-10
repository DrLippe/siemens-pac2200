"""Constants for Siemens PAC2200 integration."""

DOMAIN = "siemens_pac2200"
DEFAULT_PORT = 502
DEFAULT_SLAVE = 1
DEFAULT_SCAN_INTERVAL = 10
DEFAULT_DELAY = 2

CONF_SLAVE = "slave"
CONF_SCAN_INTERVAL = "scan_interval"
CONF_DELAY = "delay"

# (translation_key, unique_id_suffix, address, unit, device_class, state_class)
SENSOR_DEFINITIONS = [
    # Per-phase voltages L-N
    ("voltage_l1_n", "VL1N", 1, "V", "voltage", "measurement"),
    ("voltage_l2_n", "VL2N", 3, "V", "voltage", "measurement"),
    ("voltage_l3_n", "VL3N", 5, "V", "voltage", "measurement"),

    # Per-phase voltages L-L
    ("voltage_l1_l2", "VL1L2", 7, "V", "voltage", "measurement"),
    ("voltage_l2_l3", "VL2L3", 9, "V", "voltage", "measurement"),
    ("voltage_l3_l1", "VL3L1", 11, "V", "voltage", "measurement"),

    # Currents
    ("current_l1", "IL1", 13, "A", "current", "measurement"),
    ("current_l2", "IL2", 15, "A", "current", "measurement"),
    ("current_l3", "IL3", 17, "A", "current", "measurement"),

    # Apparent power
    ("apparent_power_l1", "SAL1", 19, "VA", "apparent_power", "measurement"),
    ("apparent_power_l2", "SAL2", 21, "VA", "apparent_power", "measurement"),
    ("apparent_power_l3", "SAL3", 23, "VA", "apparent_power", "measurement"),

    # Active power
    ("active_power_l1", "PAL1", 25, "W", "power", "measurement"),
    ("active_power_l2", "PAL2", 27, "W", "power", "measurement"),
    ("active_power_l3", "PAL3", 29, "W", "power", "measurement"),

    # Reactive power
    ("reactive_power_l1", "QAL1", 31, "var", "reactive_power", "measurement"),
    ("reactive_power_l2", "QAL2", 33, "var", "reactive_power", "measurement"),
    ("reactive_power_l3", "QAL3", 35, "var", "reactive_power", "measurement"),

    # Power factor
    ("power_factor_l1", "PFL1", 37, None, "power_factor", "measurement"),
    ("power_factor_l2", "PFL2", 39, None, "power_factor", "measurement"),
    ("power_factor_l3", "PFL3", 41, None, "power_factor", "measurement"),

    # Totals / averages
    ("frequency", "FREQ", 55, "Hz", "frequency", "measurement"),
    ("average_voltage_l_n", "VAVGLN", 57, "V", "voltage", "measurement"),
    ("average_voltage_l_l", "VAVGLL", 59, "V", "voltage", "measurement"),
    ("average_current", "IAVG", 61, "A", "current", "measurement"),
    ("total_apparent_power", "STOT", 63, "VA", "apparent_power", "measurement"),
    ("total_active_power", "PTOT", 65, "W", "power", "measurement"),
    ("total_reactive_power", "QTOT", 67, "var", "reactive_power", "measurement"),
    ("total_power_factor", "PFTOT", 69, None, "power_factor", "measurement"),
]