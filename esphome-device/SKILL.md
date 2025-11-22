---
name: ESPHome Device Configuration
description: Streamlines ESPHome configuration for Sonoff devices, MQTT setup, and Tasmota migrations. Maintains MQTT-first architecture with simplified firmware.
---

# ESPHome Device Configuration

Use this skill when setting up, configuring, or migrating IoT devices to ESPHome.

## When to Invoke

- Setting up a new Sonoff device with ESPHome
- Migrating a device from Tasmota to ESPHome
- Configuring MQTT topics and automations
- Troubleshooting device connectivity
- Creating consistent naming conventions across devices

## Core Principles

1. **MQTT-first architecture**: All devices communicate via MQTT, enabling flexible integrations
2. **Consistent naming**: `{location}_{device_type}_{function}` (e.g., `living_room_sonoff_light`)
3. **Minimal firmware**: Only enable features actually needed
4. **OTA updates**: Always configure for remote updates

## Workflow

### 1. New Device Setup

#### Step 1: Identify Hardware
Common Sonoff variants and their GPIO mappings:

| Device | Relay | Button | LED | Extra |
|--------|-------|--------|-----|-------|
| Sonoff Basic | GPIO12 | GPIO0 | GPIO13 | - |
| Sonoff S20 | GPIO12 | GPIO0 | GPIO13 | - |
| Sonoff S26 | GPIO12 | GPIO0 | GPIO13 | - |
| Sonoff Mini | GPIO12 | GPIO0 | GPIO13 | S1=GPIO4, S2=GPIO14 |
| Sonoff TH10/16 | GPIO12 | GPIO0 | GPIO13 | Sensor=GPIO14 |
| Sonoff 4CH | 12,5,4,15 | GPIO0 | GPIO13 | - |
| Sonoff POW R2 | GPIO12 | GPIO0 | GPIO13 | SEL=GPIO5, CF=GPIO14, CF1=GPIO13 |

#### Step 2: Generate Configuration
Use template at `templates/sonoff_basic.yaml` as starting point.

#### Step 3: Flash Device
```bash
# First time (serial)
esphome run your_device.yaml --device /dev/ttyUSB0

# Subsequent (OTA)
esphome run your_device.yaml
```

### 2. Tasmota Migration

When migrating from Tasmota:

1. **Document current Tasmota config**:
   ```
   Template: {"NAME":"...","GPIO":[...],"FLAG":...,"BASE":...}
   Topic: device_topic
   MQTT Host/Port/User
   ```

2. **Map Tasmota GPIO to ESPHome**:
   - Tasmota GPIO numbers differ from ESP8266 GPIO numbers
   - Use the hardware table above for correct mappings

3. **Flash via Tasmota OTA** (when supported):
   - Build minimal ESPHome firmware
   - Upload via Tasmota web interface
   - Note: Some devices may require serial flash

4. **Verify MQTT topics match** your existing automations

### 3. MQTT Configuration Standards

Topic structure:
```
{device_location}/{device_type}/{function}/state   # State publishing
{device_location}/{device_type}/{function}/command # Commands
```

Retain settings:
- **State topics**: retain=true (last known state)
- **Command topics**: retain=false
- **Availability**: retain=true

### 4. Common Configurations

#### Power Monitoring (POW R2)
```yaml
sensor:
  - platform: cse7766
    current:
      name: "${device_name} Current"
    voltage:
      name: "${device_name} Voltage"
    power:
      name: "${device_name} Power"
```

#### Temperature/Humidity (TH10/16)
```yaml
sensor:
  - platform: dht
    pin: GPIO14
    model: DHT22  # or DHT11, AM2302
    temperature:
      name: "${device_name} Temperature"
    humidity:
      name: "${device_name} Humidity"
```

#### Button Actions
```yaml
binary_sensor:
  - platform: gpio
    pin:
      number: GPIO0
      inverted: true
      mode: INPUT_PULLUP
    name: "${device_name} Button"
    on_press:
      - switch.toggle: relay
    on_multi_click:
      - timing:
          - ON for at most 1s
          - OFF for at most 1s
          - ON for at most 1s
        then:
          - logger.log: "Double click detected"
```

### 5. Troubleshooting

**Device not connecting to MQTT:**
- Verify WiFi credentials
- Check MQTT broker is reachable from device network
- Verify MQTT username/password
- Check `mosquitto` logs: `journalctl -u mosquitto -f`

**OTA updates failing:**
- Ensure device has sufficient memory (use minimal config)
- Try reducing log level during OTA
- Check network stability

**GPIO not responding:**
- Verify correct GPIO number for your hardware variant
- Check if pin needs pullup/pulldown
- Some pins have boot mode restrictions (GPIO0, GPIO2, GPIO15)

## File Templates

- `templates/sonoff_basic.yaml` - Basic relay device
- `templates/sonoff_pow.yaml` - Power monitoring device
- `templates/sonoff_th.yaml` - Temperature/humidity device
