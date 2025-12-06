# Bragi Protocol Complete Knowledge Base

---

# SECTION 1: COMMAND IDs (1-26)

---

## Command ID 1: Set property
- **Command ID:** 1 (Decimal) = 0x01 (Hex)
- **Command Name:** Set property
- **Payload Structure:** [PropID: 2B] [Value: 4B]
- **Payload Size:** 6 bytes
- **Description:** Sets a device property to a specified value. Property ID is 2 bytes Little-Endian, Value is 4 bytes Little-Endian.

---

## Command ID 2: Get property
- **Command ID:** 2 (Decimal) = 0x02 (Hex)
- **Command Name:** Get property
- **Payload Structure:** [PropID: 2B]
- **Payload Size:** 2 bytes
- **Description:** Reads a single property value from the device.

---

## Command ID 3: Get multiple properties
- **Command ID:** 3 (Decimal) = 0x03 (Hex)
- **Command Name:** Get multiple properties
- **Payload Structure:** [Count: 1B] [PropID1: 2B] [PropID2: 2B]...
- **Payload Size:** 1 + (Count × 2) bytes
- **Description:** Reads multiple property values in one request.

---

## Command ID 4: Test
- **Command ID:** 4 (Decimal) = 0x04 (Hex)
- **Command Name:** Test
- **Payload Structure:** Device-specific
- **Description:** Device-specific test command.

---

## Command ID 5: Unbind buffers
- **Command ID:** 5 (Decimal) = 0x05 (Hex)
- **Command Name:** Unbind buffers
- **Payload Structure:** [Count: 1B] [BufferIdx1: 1B]...
- **Payload Size:** 1 + Count bytes
- **Description:** Releases buffer bindings.

---

## Command ID 6: Write buffer begin
- **Command ID:** 6 (Decimal) = 0x06 (Hex)
- **Command Name:** Write buffer begin
- **Payload Structure:** [BufferIdx: 1B] [TotalSize: 4B] [DataChunk...]
- **Payload Size:** 5+ bytes
- **Description:** Starts a buffer write operation with total size.

---

## Command ID 7: Write buffer
- **Command ID:** 7 (Decimal) = 0x07 (Hex)
- **Command Name:** Write buffer
- **Payload Structure:** [BufferIdx: 1B] [DataChunk...]
- **Payload Size:** 1+ bytes
- **Description:** Continues writing data to an open buffer.

---

## Command ID 8: Read buffer
- **Command ID:** 8 (Decimal) = 0x08 (Hex)
- **Command Name:** Read buffer
- **Payload Structure:** [BufferIdx: 1B]
- **Payload Size:** 1 byte
- **Description:** Reads data from a buffer.

---

## Command ID 9: Describe buffer
- **Command ID:** 9 (Decimal) = 0x09 (Hex)
- **Command Name:** Describe buffer
- **Payload Structure:** [BufferIdx: 1B]
- **Payload Size:** 1 byte
- **Description:** Gets buffer information and status.

---

## Command ID 10: Calibration control
- **Command ID:** 10 (Decimal) = 0x0A (Hex)
- **Command Name:** Calibration control
- **Payload Structure:** [SubCmd: 1B] [Target: 1B]
- **Payload Size:** 2 bytes
- **Description:** Controls device calibration.

---

## Command ID 11: Create file
- **Command ID:** 11 (Decimal) = 0x0B (Hex)
- **Command Name:** Create file
- **Payload Structure:** [FileID: 2B]
- **Payload Size:** 2 bytes
- **Description:** Creates a new file on the device storage.

---

## Command ID 12: Remove file
- **Command ID:** 12 (Decimal) = 0x0C (Hex)
- **Command Name:** Remove file
- **Payload Structure:** [FileID: 2B]
- **Payload Size:** 2 bytes
- **Description:** Deletes a file from device storage.

---

## Command ID 13: Open file
- **Command ID:** 13 (Decimal) = 0x0D (Hex)
- **Command Name:** Open file
- **Payload Structure:** [BufferIdx: 1B] [FileID: 2B]
- **Payload Size:** 3 bytes
- **Description:** Opens a file into a buffer for reading/writing.

---

## Command ID 14: Reserved
- **Command ID:** 14 (Decimal) = 0x0E (Hex)
- **Command Name:** Reserved
- **Description:** Reserved for future use.

---

## Command ID 15: Reset to defaults
- **Command ID:** 15 (Decimal) = 0x0F (Hex)
- **Command Name:** Reset to defaults
- **Payload Structure:** [Set: 1B] [ID: 2B]
- **Payload Size:** 3 bytes
- **Description:** Resets settings to defaults. Set: 0=All, 1=Property, 2=File.

---

## Command ID 16: Apply firmware
- **Command ID:** 16 (Decimal) = 0x10 (Hex)
- **Command Name:** Apply firmware
- **Payload Structure:** [Count: 1B] [FileID: 2B] [00] [Type: 1B]
- **Payload Size:** 5 bytes
- **Description:** Applies firmware update from file.

---

## Command ID 17: Pairing control
- **Command ID:** 17 (Decimal) = 0x11 (Hex)
- **Command Name:** Pairing control
- **Payload Structure:** [SubCmd: 1B] [Mode: 1B] [Security: 1B]
- **Payload Size:** 3 bytes
- **Description:** Controls wireless pairing operations.

---

## Command ID 18: Ping
- **Command ID:** 18 (Decimal) = 0x12 (Hex)
- **Command Name:** Ping
- **Payload Structure:** No payload
- **Payload Size:** 0 bytes
- **Description:** Tests device connectivity, expects response.

---

## Command ID 19: Cooler autodetect ctrl
- **Command ID:** 19 (Decimal) = 0x13 (Hex)
- **Command Name:** Cooler autodetect ctrl
- **Payload Structure:** [Channel: 1B] [SubCmd: 1B]
- **Payload Size:** 2 bytes
- **Description:** Controls cooler auto-detection.

---

## Command ID 20: Light autodetect ctrl
- **Command ID:** 20 (Decimal) = 0x14 (Hex)
- **Command Name:** Light autodetect ctrl
- **Payload Structure:** [Channel: 1B] [SubCmd: 1B]
- **Payload Size:** 2 bytes
- **Description:** Controls lighting auto-detection.

---

## Command ID 21: Apply subsystem
- **Command ID:** 21 (Decimal) = 0x15 (Hex)
- **Command Name:** Apply subsystem
- **Payload Structure:** [SubsystemID: 1B]
- **Payload Size:** 1 byte
- **Description:** Applies changes to a subsystem.

---

## Command ID 22: Apply firmware ext
- **Command ID:** 22 (Decimal) = 0x16 (Hex)
- **Command Name:** Apply firmware ext
- **Payload Structure:** [00] [Count: 1B] [FileID: 2B] [00] [Type: 1B] [Algo: 1B] [Checksum: 4B]
- **Payload Size:** 11 bytes
- **Description:** Extended firmware update with checksum verification.

---

## Command ID 23: PMBus write
- **Command ID:** 23 (Decimal) = 0x17 (Hex)
- **Command Name:** PMBus write
- **Payload Structure:** [00 00] [Reg: 1B] [Size: 1B] [Data...]
- **Description:** Writes to PMBus register.

---

## Command ID 24: PMBus read
- **Command ID:** 24 (Decimal) = 0x18 (Hex)
- **Command Name:** PMBus read
- **Payload Structure:** [00 00] [Reg: 1B] [Size: 1B]
- **Payload Size:** 4 bytes
- **Description:** Reads from PMBus register.

---

## Command ID 25: Echo
- **Command ID:** 25 (Decimal) = 0x19 (Hex)
- **Command Name:** Echo
- **Payload Structure:** [Size: 1B] [Payload...]
- **Description:** Echoes back the payload data.

---

## Command ID 26: Subdevice control
- **Command ID:** 26 (Decimal) = 0x1A (Hex)
- **Command Name:** Subdevice control
- **Payload Structure:** [SubCmd: 1B]
- **Payload Size:** 1 byte
- **Description:** Controls connected subdevices.

---

# SECTION 2: PROPERTY IDs (1-120)

---

## Property ID 1: Polling rate
- **Property ID:** 1 (Decimal) = 0x0001 (Hex)
- **Property Name:** Polling rate
- **Access:** RW (Read/Write)
- **Category:** Device Settings
- **Values:**
  - 1 = 125Hz
  - 2 = 250Hz
  - 3 = 500Hz
  - 4 = 1000Hz
  - 5 = 2000Hz
  - 6 = 4000Hz
  - 7 = 8000Hz
- **Note:** This is POLLING RATE, not to be confused with other rate settings.

---

## Property ID 2: Brightness
- **Property ID:** 2 (Decimal) = 0x0002 (Hex)
- **Property Name:** Brightness (Main/Global)
- **Access:** RW (Read/Write)
- **Category:** Lighting
- **Values:** 0 to 1000 (represents 0% to 100%)
- **Note:** This is the MAIN brightness setting. Different from Property 68 (Brightness level index) and Property 109 (Dial zone brightness).

---

## Property ID 3: Operating mode
- **Property ID:** 3 (Decimal) = 0x0003 (Hex)
- **Property Name:** Operating mode
- **Access:** RW (Read/Write)
- **Category:** Device State
- **Values:**
  - 1 = Self-operated
  - 2 = Host-controlled
  - 3 = Bootloader
  - 4 = Sleep
  - 5 = MCU Boot
  - 6 = Limited Host
  - 7 = Esports
- **Note:** Controls the device operating state.

---

## Property ID 4: Debug mode
- **Property ID:** 4 (Decimal) = 0x0004 (Hex)
- **Property Name:** Debug mode
- **Access:** RW (Read/Write)
- **Category:** Development
- **Values:** Device-specific

---

## Property ID 6: Lift height
- **Property ID:** 6 (Decimal) = 0x0006 (Hex)
- **Property Name:** Lift height (Mouse)
- **Access:** RW (Read/Write)
- **Category:** Mouse Settings
- **Values:**
  - 1 = Lowest
  - 2 = Low
  - 3 = Medium
  - 4 = High
  - 5 = Highest
  - 6 = Calibrated
  - 7 = Ultra-Low
- **Note:** Mouse lift-off distance setting.

---

## Property ID 7: Angle snapping enabled
- **Property ID:** 7 (Decimal) = 0x0007 (Hex)
- **Property Name:** Angle snapping enabled
- **Access:** RW (Read/Write)
- **Category:** Mouse Settings
- **Values:**
  - 0 = Disabled
  - 1 = Enabled
- **Note:** Enable/disable setting. See Property 8 for angle value.

---

## Property ID 8: Angle snapping angle
- **Property ID:** 8 (Decimal) = 0x0008 (Hex)
- **Property Name:** Angle snapping angle
- **Access:** RW (Read/Write)
- **Category:** Mouse Settings
- **Values:** 0 to 90 (degrees)
- **Note:** The angle value. Property 7 must be enabled for this to take effect.

---

## Property ID 9: Button press debounce hack enabled
- **Property ID:** 9 (Decimal) = 0x0009 (Hex)
- **Property Name:** Button PRESS debounce hack enabled (Primary buttons)
- **Access:** RW (Read/Write)
- **Category:** Button Settings - Primary Group
- **Values:**
  - 0 = Disabled
  - 1 = Enabled
- **Note:** For PRIMARY button group PRESS. Different from Property 57 (release) and Properties 111-114 (secondary group).

---

## Property ID 10: Button press debounce hack timeout
- **Property ID:** 10 (Decimal) = 0x000A (Hex)
- **Property Name:** Button PRESS debounce hack timeout (Primary buttons)
- **Access:** RW (Read/Write)
- **Category:** Button Settings - Primary Group
- **Values:** 1 to 200 (milliseconds)
- **Note:** Timeout for PRIMARY button group PRESS debounce.

---

## Property ID 11: Power-saving mode enabled
- **Property ID:** 11 (Decimal) = 0x000B (Hex)
- **Property Name:** Power-saving mode enabled
- **Access:** RW (Read/Write)
- **Category:** Power Management
- **Values:**
  - 0 = Disabled
  - 1 = Enabled
- **Note:** Master switch for power saving. See Property 12 for specific features.

---

## Property ID 12: Power-saving mode features
- **Property ID:** 12 (Decimal) = 0x000C (Hex)
- **Property Name:** Power-saving mode features
- **Access:** RW (Read/Write)
- **Category:** Power Management
- **Values:** Bitmask
  - Bit 0 = Disable LEDs
  - Bit 1 = Lower Max Brightness
  - Bit 2 = Disable Vibration
- **Note:** Which features to enable when power-saving is active.

---

## Property ID 13: Automatic sleep enabled
- **Property ID:** 13 (Decimal) = 0x000D (Hex)
- **Property Name:** Automatic sleep enabled
- **Access:** RW (Read/Write)
- **Category:** Power Management
- **Values:**
  - 0 = Disallowed
  - 1 = Allowed
- **Note:** Whether device can auto-sleep. See Properties 14 and 55 for timeouts.

---

## Property ID 14: Automatic sleep timeout normal
- **Property ID:** 14 (Decimal) = 0x000E (Hex)
- **Property Name:** Automatic sleep timeout (NORMAL mode)
- **Access:** RW (Read/Write)
- **Category:** Power Management
- **Values:** Milliseconds (unsigned integer)
- **Note:** Sleep timeout in NORMAL mode. Different from Property 55 (power-save mode timeout).

---

## Property ID 15: Battery charge level
- **Property ID:** 15 (Decimal) = 0x000F (Hex)
- **Property Name:** Battery charge level
- **Access:** RO (Read Only)
- **Category:** Battery
- **Values:** 0 to 1000 (represents 0.0% to 100.0%)
- **Note:** Current battery percentage. Different from Property 16 (charge status).

---

## Property ID 16: Battery charge status
- **Property ID:** 16 (Decimal) = 0x0010 (Hex)
- **Property Name:** Battery charge status
- **Access:** RO (Read Only)
- **Category:** Battery
- **Values:**
  - 0 = Unknown
  - 1 = Charging
  - 2 = Draining
  - 3 = Unaffected
- **Note:** Charging state. Different from Property 15 (charge level).

---

## Property ID 17: USB VID
- **Property ID:** 17 (Decimal) = 0x0011 (Hex)
- **Property Name:** USB VID (Vendor ID)
- **Access:** RO (Read Only)
- **Category:** Device Info
- **Values:** Unsigned integer
- **Note:** USB Vendor ID. Different from Property 18 (PID).

---

## Property ID 18: USB PID
- **Property ID:** 18 (Decimal) = 0x0012 (Hex)
- **Property Name:** USB PID (Product ID)
- **Access:** RO (Read Only)
- **Category:** Device Info
- **Values:** Unsigned integer
- **Note:** USB Product ID. Different from Property 17 (VID).

---

## Property ID 19: Firmware version
- **Property ID:** 19 (Decimal) = 0x0013 (Hex)
- **Property Name:** Firmware version (Main)
- **Access:** RO (Read Only)
- **Category:** Version Info
- **Format:** 4 bytes [Major] [Minor] [Build LSB] [Build MSB]
- **Note:** MAIN firmware version. Different from Properties 20-22 (bootloader, secondary chip versions).

---

## Property ID 20: Bootloader version
- **Property ID:** 20 (Decimal) = 0x0014 (Hex)
- **Property Name:** Bootloader version
- **Access:** RO (Read Only)
- **Category:** Version Info
- **Format:** 4 bytes [Major] [Minor] [Build LSB] [Build MSB]
- **Note:** Bootloader version. Different from Property 19 (firmware).

---

## Property ID 21: Secondary chip firmware version
- **Property ID:** 21 (Decimal) = 0x0015 (Hex)
- **Property Name:** Secondary chip firmware version
- **Access:** RO (Read Only)
- **Category:** Version Info
- **Format:** 4 bytes [Major] [Minor] [Build LSB] [Build MSB]
- **Note:** Secondary chip firmware. Different from Property 19 (main firmware).

---

## Property ID 22: Secondary chip bootloader version
- **Property ID:** 22 (Decimal) = 0x0016 (Hex)
- **Property Name:** Secondary chip bootloader version
- **Access:** RO (Read Only)
- **Category:** Version Info
- **Format:** 4 bytes [Major] [Minor] [Build LSB] [Build MSB]

---

## Property ID 23: RF power
- **Property ID:** 23 (Decimal) = 0x0017 (Hex)
- **Property Name:** RF power (Radio Frequency)
- **Access:** RW (Read/Write)
- **Category:** Wireless
- **Values:** -128 to 127 (dBm)
- **Note:** RF transmission power. Different from Properties 76-78 (Bluetooth powers).

---

## Property ID 24-29: Mouse DPI Stages 1-5 and Sniper
- **Property ID 24:** DPI Stage 1 (0x0018) - Combined X/Y resolution
- **Property ID 25:** DPI Stage 2 (0x0019) - Combined X/Y resolution
- **Property ID 26:** DPI Stage 3 (0x001A) - Combined X/Y resolution
- **Property ID 27:** DPI Stage 4 (0x001B) - Combined X/Y resolution
- **Property ID 28:** DPI Stage 5 (0x001C) - Combined X/Y resolution
- **Property ID 29:** DPI Stage Sniper (0x001D) - Combined X/Y resolution
- **Access:** RW (Read/Write)
- **Category:** Mouse DPI - Stored Stages (Combined)
- **Values:** 1 to 65535 (DPI)
- **Note:** These are STORED stage values with combined X/Y. For separate X/Y, see Properties 35-46.

---

## Property ID 30: Current DPI stage index
- **Property ID:** 30 (Decimal) = 0x001E (Hex)
- **Property Name:** Current stored mouse sensor resolution stage index
- **Access:** RW (Read/Write)
- **Category:** Mouse DPI
- **Values:** 0 to 4 (stage index)
- **Note:** Which DPI stage is currently active.

---

## Property ID 31: Enabled DPI stages
- **Property ID:** 31 (Decimal) = 0x001F (Hex)
- **Property Name:** Enabled stored mouse sensor resolution stages
- **Access:** RW (Read/Write)
- **Category:** Mouse DPI
- **Values:** Bitmask
  - Bit 0 = Stage 1
  - Bit 1 = Stage 2
  - Bit 2 = Stage 3
  - Bit 3 = Stage 4
  - Bit 4 = Stage 5
  - Bit 31 = Sniper

---

## Property ID 32: Mouse sensor resolution (Current)
- **Property ID:** 32 (Decimal) = 0x0020 (Hex)
- **Property Name:** Mouse sensor resolution (CURRENT/Active)
- **Access:** RW (Read/Write)
- **Category:** Mouse DPI
- **Values:** 1 to 65535 (DPI)
- **Note:** This is the CURRENT active DPI, not a stored stage. Different from Properties 24-29 (stored stages).

---

## Property ID 33: Mouse sensor resolution X
- **Property ID:** 33 (Decimal) = 0x0021 (Hex)
- **Property Name:** Mouse sensor resolution X (CURRENT)
- **Access:** RW (Read/Write)
- **Category:** Mouse DPI
- **Values:** 1 to 65535 (DPI X-axis)
- **Note:** Current X-axis DPI. Different from Property 34 (Y-axis).

---

## Property ID 34: Mouse sensor resolution Y
- **Property ID:** 34 (Decimal) = 0x0022 (Hex)
- **Property Name:** Mouse sensor resolution Y (CURRENT)
- **Access:** RW (Read/Write)
- **Category:** Mouse DPI
- **Values:** 1 to 65535 (DPI Y-axis)
- **Note:** Current Y-axis DPI. Different from Property 33 (X-axis).

---

## Property ID 35-46: DPI Stages X/Y Separate
- **Property ID 35-36:** Stage 1 X/Y (0x0023, 0x0024)
- **Property ID 37-38:** Stage 2 X/Y (0x0025, 0x0026)
- **Property ID 39-40:** Stage 3 X/Y (0x0027, 0x0028)
- **Property ID 41-42:** Stage 4 X/Y (0x0029, 0x002A)
- **Property ID 43-44:** Stage 5 X/Y (0x002B, 0x002C)
- **Property ID 45-46:** Sniper X/Y (0x002D, 0x002E)
- **Access:** RW (Read/Write)
- **Category:** Mouse DPI - Stored Stages (Separate X/Y)
- **Values:** 1 to 65535 (DPI)
- **Note:** Separate X/Y values for each stage. For combined values, see Properties 24-29.

---

## Property ID 47-52: DPI Stage Colors
- **Property ID 47:** Stage 1 Color (0x002F)
- **Property ID 48:** Stage 2 Color (0x0030)
- **Property ID 49:** Stage 3 Color (0x0031)
- **Property ID 50:** Stage 4 Color (0x0032)
- **Property ID 51:** Stage 5 Color (0x0033)
- **Property ID 52:** Sniper Color (0x0034)
- **Access:** RW (Read/Write)
- **Category:** Mouse DPI - Stage Colors
- **Format:** [Blue] [Green] [Red] [00]
- **Note:** LED color for each DPI stage indicator.

---

## Property ID 53: Wireless mode switch position
- **Property ID:** 53 (Decimal) = 0x0035 (Hex)
- **Property Name:** Wireless mode switch position
- **Access:** RO (Read Only)
- **Category:** Wireless
- **Values:**
  - 0 = Off
  - 1 = BLE (Bluetooth Low Energy)
  - 2 = RF (Radio Frequency)
- **Note:** Physical switch position. Different from Property 58 (connection mode setting).

---

## Property ID 54: Connected subdevices bitmap
- **Property ID:** 54 (Decimal) = 0x0036 (Hex)
- **Property Name:** Connected subdevices bitmap
- **Access:** RO (Read Only)
- **Category:** Wireless
- **Values:** Bitfield (addresses 1-31)

---

## Property ID 55: Automatic sleep timeout power save
- **Property ID:** 55 (Decimal) = 0x0037 (Hex)
- **Property Name:** Automatic sleep timeout (POWER-SAVE mode)
- **Access:** RW (Read/Write)
- **Category:** Power Management
- **Values:** Milliseconds (unsigned integer)
- **Note:** Sleep timeout in POWER-SAVE mode. Different from Property 14 (normal mode timeout).

---

## Property ID 56: Button release debounce hack timeout
- **Property ID:** 56 (Decimal) = 0x0038 (Hex)
- **Property Name:** Button RELEASE debounce hack timeout (Primary buttons)
- **Access:** RW (Read/Write)
- **Category:** Button Settings - Primary Group
- **Values:** 1 to 200 (milliseconds)
- **Note:** Timeout for PRIMARY button RELEASE. Different from Property 10 (press timeout).

---

## Property ID 57: Button release debounce hack enabled
- **Property ID:** 57 (Decimal) = 0x0039 (Hex)
- **Property Name:** Button RELEASE debounce hack enabled (Primary buttons)
- **Access:** RW (Read/Write)
- **Category:** Button Settings - Primary Group
- **Values:**
  - 0 = Disabled
  - 1 = Enabled
- **Note:** For PRIMARY button RELEASE. Different from Property 9 (press enabled).

---

## Property ID 58: Connection mode
- **Property ID:** 58 (Decimal) = 0x003A (Hex)
- **Property Name:** Connection mode (Setting)
- **Access:** RW (Read/Write)
- **Category:** Wireless
- **Values:**
  - 0 = USB
  - 1 = RF
  - 2 = BLE1
  - 3 = BLE2
  - 6 = RF+BLE
  - 7 = USB+BLE
  - 8 = BLE3
- **Note:** Connection mode SETTING. Different from Property 53 (physical switch position).

---

## Property ID 59-60: Surface calibration
- **Property ID 59:** Surface calibration preset mode (0x003B)
  - Values: 0=Calibrated, 1=Stored Preset, 2=File Preset
- **Property ID 60:** Surface calibration preset index (0x003C)
  - Values: Unsigned number
- **Access:** RW (Read/Write)
- **Category:** Mouse Settings

---

## Property ID 61-62: Storage info
- **Property ID 61:** Total storage size (0x003D) - RO - Bytes
- **Property ID 62:** Free storage size (0x003E) - RO - Bytes
- **Category:** Device Info

---

## Property ID 63: Maximum brightness limit enabled
- **Property ID:** 63 (Decimal) = 0x003F (Hex)
- **Property Name:** Maximum brightness limit enabled
- **Access:** RW (Read/Write)
- **Category:** Lighting
- **Values:**
  - 0 = Disabled
  - 1 = Enabled
- **Note:** Limits max brightness. Different from Property 2 (brightness value).

---

## Property ID 64: Idle time
- **Property ID:** 64 (Decimal) = 0x0040 (Hex)
- **Property Name:** Idle time
- **Access:** RO (Read Only)
- **Category:** Device State
- **Values:** Seconds

---

## Property ID 65: Physical keyboard layout
- **Property ID:** 65 (Decimal) = 0x0041 (Hex)
- **Property Name:** Physical keyboard layout
- **Access:** RO (Read Only)
- **Category:** Keyboard
- **Values:**
  - 1 = ANSI
  - 2 = ISO
  - 3 = BR (Brazilian)
  - 4 = JP (Japanese)
  - 5 = KR (Korean)

---

## Property ID 66-67: RF test settings
- **Property ID 66:** RF test mode (0x0042)
  - Values: 1=Single, 2=Modulated, 3=Rx, 4=Tx PER, 5=Rx PER
- **Property ID 67:** RF test channel number (0x0043)
  - Values: 0 to 80
- **Access:** RW (Read/Write)
- **Category:** Testing

---

## Property ID 68: Brightness level index
- **Property ID:** 68 (Decimal) = 0x0044 (Hex)
- **Property Name:** Brightness level index
- **Access:** RW (Read/Write)
- **Category:** Lighting
- **Values:** Device-specific index
- **Note:** This is a brightness INDEX/preset. Different from Property 2 (actual brightness value 0-1000).

---

## Property ID 69: Win lock enabled
- **Property ID:** 69 (Decimal) = 0x0045 (Hex)
- **Property Name:** Win lock enabled
- **Access:** RW (Read/Write)
- **Category:** Keyboard
- **Values:**
  - 0 = Disabled (Windows key works)
  - 1 = Enabled (Windows key blocked)
- **Note:** Master switch. See Property 74 for which shortcuts are blocked.

---

## Property ID 70-71: Sidetone settings
- **Property ID 70:** Sidetone muted (0x0046)
  - Values: 0=Unmuted, 1=Muted
- **Property ID 71:** Sidetone level (0x0047)
  - Values: 0 to 1000
- **Access:** RW (Read/Write)
- **Category:** Audio (Headset)

---

## Property ID 72: External power source present
- **Property ID:** 72 (Decimal) = 0x0048 (Hex)
- **Property Name:** External power source present
- **Access:** RO (Read Only)
- **Category:** Power
- **Values:**
  - 0 = Absent
  - 1 = Present

---

## Property ID 73: Profile indication color
- **Property ID:** 73 (Decimal) = 0x0049 (Hex)
- **Property Name:** Profile indication color
- **Access:** RW (Read/Write)
- **Category:** Lighting - Indicators
- **Format:** [Blue] [Green] [Red] [00]
- **Note:** Color for profile indicator. Different from Properties 92-94 (other indicator colors).

---

## Property ID 74: Win lock disabled shortcuts bitmap
- **Property ID:** 74 (Decimal) = 0x004A (Hex)
- **Property Name:** Win lock disabled shortcuts bitmap
- **Access:** RW (Read/Write)
- **Category:** Keyboard
- **Values:** Bitmask
  - Bit 0 = Windows Key
  - Bit 1 = Alt+Tab
  - Bit 2 = Alt+F4
  - Bit 3 = Shift+Tab
- **Note:** Which shortcuts to block when Win lock is enabled (Property 69).

---

## Property ID 75, 102-107: Wireless encryption status (Subdevices 1-7)
- **Property ID 75:** Subdevice 1 encryption status (0x004B)
- **Property ID 102:** Subdevice 2 encryption status (0x0066)
- **Property ID 103:** Subdevice 3 encryption status (0x0067)
- **Property ID 104:** Subdevice 4 encryption status (0x0068)
- **Property ID 105:** Subdevice 5 encryption status (0x0069)
- **Property ID 106:** Subdevice 6 encryption status (0x006A)
- **Property ID 107:** Subdevice 7 encryption status (0x006B)
- **Access:** RO (Read Only)
- **Category:** Wireless Security
- **Values:**
  - 0 = Encrypted (Unsecure)
  - 1 = Unencrypted
  - 2 = Invalid Key
  - 3 = Established
  - 4 = Secure
  - 5 = No Device

---

## Property ID 76-78: Bluetooth/RF power settings
- **Property ID 76:** Bluetooth power (0x004C) - Normal BT power
- **Property ID 77:** Bluetooth pairing power (0x004D) - BT power during pairing
- **Property ID 78:** RF pairing power (0x004E) - RF power during pairing
- **Access:** RW (Read/Write)
- **Category:** Wireless
- **Values:** -128 to 127 (dBm)
- **Note:** Different from Property 23 (RF normal power).

---

## Property ID 79-81: Hardware profile DPI stage indices
- **Property ID 79:** Profile 1 active DPI stage (0x004F)
- **Property ID 80:** Profile 2 active DPI stage (0x0050)
- **Property ID 81:** Profile 3 active DPI stage (0x0051)
- **Access:** RW (Read/Write)
- **Category:** Hardware Profiles
- **Values:** 0 to 4 (stage index)

---

## Property ID 82: Ambidextrous mode
- **Property ID:** 82 (Decimal) = 0x0052 (Hex)
- **Property Name:** Ambidextrous mode
- **Access:** RW (Read/Write)
- **Category:** Mouse Settings
- **Values:**
  - 0 = Right-handed
  - 1 = Left-handed

---

## Property ID 83: Battery charge voltage
- **Property ID:** 83 (Decimal) = 0x0053 (Hex)
- **Property Name:** Battery charge voltage
- **Access:** RO (Read Only)
- **Category:** Battery
- **Values:** Millivolts (mV)
- **Note:** Raw voltage. Different from Property 15 (percentage).

---

## Property ID 84: MCU Bootloader button status
- **Property ID:** 84 (Decimal) = 0x0054 (Hex)
- **Property Name:** MCU Bootloader button status
- **Access:** RO (Read Only)
- **Category:** Device State
- **Values:**
  - 0 = Not pressed
  - 1 = Pressed

---

## Property ID 85-91: Cooler and LED module info
- **Property ID 85:** Cooler product line ID (0x0055) - 0-255
- **Property ID 86:** Cooler vendor ID (0x0056) - 0-255
- **Property ID 87:** Cooler pump version ID (0x0057) - 0-65535
- **Property ID 88:** Cooler radiator size (0x0058) - 0-65535
- **Property ID 89:** LED module product line ID (0x0059) - 0-255
- **Property ID 90:** LED module vendor ID (0x005A) - 0-255
- **Property ID 91:** LED module version ID (0x005B) - 0-65535
- **Access:** RO (Read Only)
- **Category:** Component Info

---

## Property ID 92-94: Indicator colors
- **Property ID 92:** Brightness indication color (0x005C)
- **Property ID 93:** Win lock enabled indication color (0x005D)
- **Property ID 94:** Win lock disabled indication color (0x005E)
- **Access:** RW (Read/Write)
- **Category:** Lighting - Indicators
- **Format:** [Blue] [Green] [Red] [00]
- **Note:** Different indicator colors. See also Property 73 (profile color).

---

## Property ID 95: Wireless firmware variant
- **Property ID:** 95 (Decimal) = 0x005F (Hex)
- **Property Name:** Wireless firmware variant
- **Access:** RO (Read Only)
- **Category:** Version Info
- **Values:**
  - 0 = P2P (Point-to-Point)
  - 1 = Multipoint
  - 2 = Configurable

---

## Property ID 96: Dial ring rotation
- **Property ID:** 96 (Decimal) = 0x0060 (Hex)
- **Property Name:** Dial ring rotation
- **Access:** RO (Read Only)
- **Category:** Input
- **Values:** Signed value (steps)

---

## Property ID 97: Brightness adjustment step
- **Property ID:** 97 (Decimal) = 0x0061 (Hex)
- **Property Name:** Brightness adjustment step
- **Access:** RW (Read/Write)
- **Category:** Lighting
- **Values:** 0 to 1000
- **Note:** Step size for brightness changes. Different from Property 2 (brightness value).

---

## Property ID 98-100: Indication behaviors
- **Property ID 98:** Profile indication behavior (0x0062)
- **Property ID 99:** Win lock indication behavior (0x0063)
- **Property ID 100:** Dial mode indication behavior (0x0064)
- **Access:** RW (Read/Write)
- **Category:** Lighting - Indicators
- **Values:**
  - 0 = Disabled
  - 1 = Temporary
  - 2 = Continuous

---

## Property ID 101: Exceptional state
- **Property ID:** 101 (Decimal) = 0x0065 (Hex)
- **Property Name:** Exceptional state
- **Access:** RO (Read Only)
- **Category:** Device State
- **Values:**
  - 0 = Normal
  - 1 = Failsafe
  - 2 = Malfunction
  - 3 = Standalone

---

## Property ID 108: Active dial mode index
- **Property ID:** 108 (Decimal) = 0x006C (Hex)
- **Property Name:** Active dial mode index
- **Access:** RW (Read/Write)
- **Category:** Input
- **Values:** 0 to 255

---

## Property ID 109: Dial zone brightness
- **Property ID:** 109 (Decimal) = 0x006D (Hex)
- **Property Name:** Dial zone brightness
- **Access:** RW (Read/Write)
- **Category:** Lighting
- **Values:** 0 to 1000
- **Note:** Brightness for dial zone specifically. Different from Property 2 (main brightness).

---

## Property ID 110: Active hardware profile index
- **Property ID:** 110 (Decimal) = 0x006E (Hex)
- **Property Name:** Active hardware profile index
- **Access:** RW (Read/Write)
- **Category:** Hardware Profiles
- **Values:** 0 to 65535

---

## Property ID 111-114: Secondary button group debounce
- **Property ID 111:** Secondary button PRESS debounce enabled (0x006F)
- **Property ID 112:** Secondary button PRESS debounce timeout (0x0070) - 1-200ms
- **Property ID 113:** Secondary button RELEASE debounce enabled (0x0071)
- **Property ID 114:** Secondary button RELEASE debounce timeout (0x0072) - 1-200ms
- **Access:** RW (Read/Write)
- **Category:** Button Settings - Secondary Group
- **Note:** For SECONDARY button group. Different from Properties 9-10, 56-57 (primary group).

---

## Property ID 115: Wireless connection configuration
- **Property ID:** 115 (Decimal) = 0x0073 (Hex)
- **Property Name:** Wireless connection configuration
- **Access:** RW (Read/Write)
- **Category:** Wireless
- **Values:**
  - 0 = Point-to-point
  - 1 = 3-in-1
  - 2 = 2-in-1

---

# SECTION 3: FILE IDs

---

## File ID 1-10: System Files
- **File ID 1:** System configuration
- **File ID 2:** User settings
- **File ID 3:** Calibration data
- **File ID 4:** Firmware image
- **File ID 5:** Bootloader image

---

## File ID 18: Firmware file
- **File ID:** 18 (Decimal) = 0x0012 (Hex)
- **File Name:** Firmware file
- **Description:** Main firmware image file

---

# SECTION 4: PROTOCOL REFERENCE

---

## Header Structure
- **Byte 0 bits 0-2:** Target ID (0=Device, 1-7=Subdevices)
- **Byte 0 bit 3:** ACK flag (1=Request reply, 0=No reply)
- **Byte 0 bits 4-7:** Reserved (must be 0)
- **Byte 1 bits 0-6:** Command ID
- **Byte 1 bit 7:** Reserved (must be 0)
- **Standard header for main device with ACK:** 0x08

---

## Byte Order
- All multi-byte values use Little-Endian format
- LSB (Least Significant Byte) comes first
- Example: Value 19 = bytes [0x13, 0x00]
- Example: Value 256 = bytes [0x00, 0x01]
- Example: Value 500 = bytes [0xF4, 0x01]

---

## Packet Format
- Total packet size: 64 bytes
- Bytes 0-1: Header
- Bytes 2+: Payload
- Unused bytes: Padded with 0x00
