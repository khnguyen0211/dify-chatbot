"""
Bragi Protocol Helper Functions
Phase 1: Foundation Layer - Little-Endian Conversion & Command Specifications
"""

import json
from typing import List, Dict, Optional


# ============================================================================
# LITTLE-ENDIAN CONVERSION HELPERS
# ============================================================================

def to_le_2bytes(value: int) -> List[int]:
    """
    Convert integer to 2-byte Little-Endian array.
    
    Args:
        value: Integer value (0-65535)
        
    Returns:
        List of 2 bytes [LSB, MSB]
        
    Examples:
        to_le_2bytes(19) -> [0x13, 0x00]
        to_le_2bytes(256) -> [0x00, 0x01]
        to_le_2bytes(65535) -> [0xFF, 0xFF]
    """
    if value < 0 or value > 0xFFFF:
        raise ValueError(f"Value {value} out of range for 2 bytes (0-65535)")
    
    return [value & 0xFF, (value >> 8) & 0xFF]


def to_le_4bytes(value: int) -> List[int]:
    """
    Convert integer to 4-byte Little-Endian array.
    
    Args:
        value: Integer value (0-4294967295)
        
    Returns:
        List of 4 bytes [LSB, ..., MSB]
        
    Examples:
        to_le_4bytes(3) -> [0x03, 0x00, 0x00, 0x00]
        to_le_4bytes(256) -> [0x00, 0x01, 0x00, 0x00]
    """
    if value < 0 or value > 0xFFFFFFFF:
        raise ValueError(f"Value {value} out of range for 4 bytes (0-4294967295)")
    
    return [
        value & 0xFF,
        (value >> 8) & 0xFF,
        (value >> 16) & 0xFF,
        (value >> 24) & 0xFF
    ]


def from_le_2bytes(bytes_array: List[int]) -> int:
    """
    Convert 2-byte Little-Endian array to integer.
    
    Args:
        bytes_array: List of 2 bytes [LSB, MSB]
        
    Returns:
        Integer value
        
    Examples:
        from_le_2bytes([0x13, 0x00]) -> 19
        from_le_2bytes([0x00, 0x01]) -> 256
    """
    if len(bytes_array) < 2:
        raise ValueError(f"Need at least 2 bytes, got {len(bytes_array)}")
    
    return bytes_array[0] | (bytes_array[1] << 8)


def from_le_4bytes(bytes_array: List[int]) -> int:
    """
    Convert 4-byte Little-Endian array to integer.
    
    Args:
        bytes_array: List of 4 bytes [LSB, ..., MSB]
        
    Returns:
        Integer value
        
    Examples:
        from_le_4bytes([0x03, 0x00, 0x00, 0x00]) -> 3
        from_le_4bytes([0x00, 0x01, 0x00, 0x00]) -> 256
    """
    if len(bytes_array) < 4:
        raise ValueError(f"Need at least 4 bytes, got {len(bytes_array)}")
    
    return (bytes_array[0] | 
            (bytes_array[1] << 8) | 
            (bytes_array[2] << 16) | 
            (bytes_array[3] << 24))


# ============================================================================
# COMMAND SPECIFICATIONS & CONSTANTS
# ============================================================================

# Priority Commands: Commands that require strict payload validation
PRIORITY_COMMANDS = {1, 2, 3, 5, 6, 7, 9, 11, 12, 13, 16, 17, 18, 21, 22}

# Complete Command Specifications (All 26 commands)
COMMAND_SPECS = {
    1: {"name": "Set property", "payload": "[PropID: 2B] [Value: 4B]"},
    2: {"name": "Get property", "payload": "[PropID: 2B]"},
    3: {"name": "Get multiple properties", "payload": "[Count: 1B] [PropID1: 2B] [PropID2: 2B]..."},
    4: {"name": "Test", "payload": "Device-specific payload"},
    5: {"name": "Unbind buffers", "payload": "[Count: 1B] [BufferIdx1: 1B]..."},
    6: {"name": "Write buffer begin", "payload": "[BufferIdx: 1B] [TotalSize: 4B] [DataChunk...]"},
    7: {"name": "Write buffer", "payload": "[BufferIdx: 1B] [DataChunk...]"},
    8: {"name": "Read buffer", "payload": "[BufferIdx: 1B]"},
    9: {"name": "Describe buffer", "payload": "[BufferIdx: 1B]"},
    10: {"name": "Calibration control", "payload": "[SubCmd: 1B] [Target: 1B]"},
    11: {"name": "Create file", "payload": "[FileID: 2B]"},
    12: {"name": "Remove file", "payload": "[FileID: 2B]"},
    13: {"name": "Open file", "payload": "[BufferIdx: 1B] [FileID: 2B]"},
    14: {"name": "Reserved", "payload": "-"},
    15: {"name": "Reset to defaults", "payload": "[Set: 1B] [ID: 2B]"},
    16: {"name": "Apply firmware", "payload": "[Count: 1B] [FileID: 2B] [00] [Type: 1B]"},
    17: {"name": "Pairing control", "payload": "[SubCmd: 1B] [Mode: 1B] [Security: 1B]"},
    18: {"name": "Ping", "payload": "No Payload"},
    19: {"name": "Cooler autodetect ctrl", "payload": "[Channel: 1B] [SubCmd: 1B]"},
    20: {"name": "Light autodetect ctrl", "payload": "[Channel: 1B] [SubCmd: 1B]"},
    21: {"name": "Apply subsystem", "payload": "[SubsystemID: 1B]"},
    22: {"name": "Apply firmware ext", "payload": "[00] [Count: 1B] [FileID: 2B] [00] [Type: 1B] [Algo: 1B] [Checksum: 4B]"},
    23: {"name": "PMBus write", "payload": "[00 00] [Reg: 1B] [Size: 1B] [Data...]"},
    24: {"name": "PMBus read", "payload": "[00 00] [Reg: 1B] [Size: 1B]"},
    25: {"name": "Echo", "payload": "[Size: 1B] [Payload...]"},
    26: {"name": "Subdevice control", "payload": "[SubCmd: 1B]"},
}


class PayloadError(Exception):
    """
    Custom exception for payload validation errors.
    
    Attributes:
        message: Error description
        needs_rag_lookup: Whether this error requires RAG lookup for resolution
        param_name: Name of parameter that needs lookup (e.g., 'property_name')
    """
    def __init__(self, message: str, needs_rag_lookup: bool = False, param_name: Optional[str] = None):
        super().__init__(message)
        self.needs_rag_lookup = needs_rag_lookup
        self.param_name = param_name


# ============================================================================
# PAYLOAD BUILDERS FOR PRIORITY COMMANDS
# ============================================================================

def build_payload_cmd_01(params: Dict) -> List[int]:
    """
    Command 1: Set property
    Payload: [PropID: 2B] [Value: 4B]
    Total: 6 bytes
    """
    property_id = params.get('property_id')
    value = params.get('value')
    
    if property_id is None:
        raise PayloadError("property_id required for SET command", 
                          needs_rag_lookup=True, param_name="property_name")
    if value is None:
        raise PayloadError("value required for SET command")
    
    payload = []
    payload.extend(to_le_2bytes(property_id))
    payload.extend(to_le_4bytes(value))
    return payload


def build_payload_cmd_02(params: Dict) -> List[int]:
    """
    Command 2: Get property
    Payload: [PropID: 2B]
    Total: 2 bytes
    """
    property_id = params.get('property_id')
    
    if property_id is None:
        raise PayloadError("property_id required for GET command",
                          needs_rag_lookup=True, param_name="property_name")
    
    return to_le_2bytes(property_id)


def build_payload_cmd_03(params: Dict) -> List[int]:
    """
    Command 3: Get multiple properties
    Payload: [Count: 1B] [PropID1: 2B] [PropID2: 2B]...
    Total: 1 + (Count × 2) bytes
    """
    property_ids = params.get('property_ids', [])
    
    if not property_ids:
        raise PayloadError("property_ids array required for GET MULTIPLE command")
    
    count = len(property_ids)
    if count > 255:
        raise PayloadError("Maximum 255 properties allowed")
    
    payload = [count]
    for prop_id in property_ids:
        payload.extend(to_le_2bytes(prop_id))
    return payload


def build_payload_cmd_05(params: Dict) -> List[int]:
    """
    Command 5: Unbind buffers
    Payload: [Count: 1B] [BufferIdx1: 1B]...
    Total: 1 + Count bytes
    """
    buffer_indices = params.get('buffer_indices', [])
    
    if not buffer_indices:
        raise PayloadError("buffer_indices array required for UNBIND BUFFERS command")
    
    count = len(buffer_indices)
    if count > 255:
        raise PayloadError("Maximum 255 buffer indices allowed")
    
    payload = [count]
    for idx in buffer_indices:
        if idx < 0 or idx > 255:
            raise PayloadError(f"Buffer index {idx} out of range (0-255)")
        payload.append(idx)
    return payload


def build_payload_cmd_06(params: Dict) -> List[int]:
    """
    Command 6: Write buffer begin
    Payload: [BufferIdx: 1B] [TotalSize: 4B] [DataChunk...]
    Total: 5+ bytes (DataChunk is optional/variable)
    """
    buffer_idx = params.get('buffer_idx')
    total_size = params.get('total_size')
    data_chunk = params.get('data_chunk', [])
    
    if buffer_idx is None:
        raise PayloadError("buffer_idx required for WRITE BUFFER BEGIN command")
    if total_size is None:
        raise PayloadError("total_size required for WRITE BUFFER BEGIN command")
    
    if buffer_idx < 0 or buffer_idx > 255:
        raise PayloadError(f"Buffer index {buffer_idx} out of range (0-255)")
    
    payload = [buffer_idx]
    payload.extend(to_le_4bytes(total_size))
    payload.extend(data_chunk)  # Optional data chunk
    return payload


def build_payload_cmd_07(params: Dict) -> List[int]:
    """
    Command 7: Write buffer
    Payload: [BufferIdx: 1B] [DataChunk...]
    Total: 1+ bytes (DataChunk is variable)
    """
    buffer_idx = params.get('buffer_idx')
    data_chunk = params.get('data_chunk', [])
    
    if buffer_idx is None:
        raise PayloadError("buffer_idx required for WRITE BUFFER command")
    
    if buffer_idx < 0 or buffer_idx > 255:
        raise PayloadError(f"Buffer index {buffer_idx} out of range (0-255)")
    
    payload = [buffer_idx]
    payload.extend(data_chunk)
    return payload


def build_payload_cmd_09(params: Dict) -> List[int]:
    """
    Command 9: Describe buffer
    Payload: [BufferIdx: 1B]
    Total: 1 byte
    """
    buffer_idx = params.get('buffer_idx')
    
    if buffer_idx is None:
        raise PayloadError("buffer_idx required for DESCRIBE BUFFER command")
    
    if buffer_idx < 0 or buffer_idx > 255:
        raise PayloadError(f"Buffer index {buffer_idx} out of range (0-255)")
    
    return [buffer_idx]


def build_payload_cmd_11(params: Dict) -> List[int]:
    """
    Command 11: Create file
    Payload: [FileID: 2B]
    Total: 2 bytes
    """
    file_id = params.get('file_id')
    
    if file_id is None:
        raise PayloadError("file_id required for CREATE FILE command",
                          needs_rag_lookup=True, param_name="file_name")
    
    return to_le_2bytes(file_id)


def build_payload_cmd_12(params: Dict) -> List[int]:
    """
    Command 12: Remove file
    Payload: [FileID: 2B]
    Total: 2 bytes
    """
    file_id = params.get('file_id')
    
    if file_id is None:
        raise PayloadError("file_id required for REMOVE FILE command",
                          needs_rag_lookup=True, param_name="file_name")
    
    return to_le_2bytes(file_id)


def build_payload_cmd_13(params: Dict) -> List[int]:
    """
    Command 13: Open file
    Payload: [BufferIdx: 1B] [FileID: 2B]
    Total: 3 bytes
    """
    buffer_idx = params.get('buffer_idx', 0)  # Default to buffer 0
    file_id = params.get('file_id')
    
    if file_id is None:
        raise PayloadError("file_id required for OPEN FILE command",
                          needs_rag_lookup=True, param_name="file_name")
    
    if buffer_idx < 0 or buffer_idx > 255:
        raise PayloadError(f"Buffer index {buffer_idx} out of range (0-255)")
    
    payload = [buffer_idx]
    payload.extend(to_le_2bytes(file_id))
    return payload


def build_payload_cmd_16(params: Dict) -> List[int]:
    """
    Command 16: Apply firmware
    Payload: [Count: 1B] [FileID: 2B] [00] [Type: 1B]
    Total: 5 bytes
    """
    count = params.get('count', 1)  # Default to 1
    file_id = params.get('file_id')
    firmware_type = params.get('type', 0)  # Default to 0
    
    if file_id is None:
        raise PayloadError("file_id required for APPLY FIRMWARE command",
                          needs_rag_lookup=True, param_name="file_name")
    
    if count < 0 or count > 255:
        raise PayloadError(f"Count {count} out of range (0-255)")
    if firmware_type < 0 or firmware_type > 255:
        raise PayloadError(f"Type {firmware_type} out of range (0-255)")
    
    payload = [count]
    payload.extend(to_le_2bytes(file_id))
    payload.append(0x00)  # Padding byte
    payload.append(firmware_type)
    return payload


def build_payload_cmd_17(params: Dict) -> List[int]:
    """
    Command 17: Pairing control
    Payload: [SubCmd: 1B] [Mode: 1B] [Security: 1B]
    Total: 3 bytes
    """
    sub_cmd = params.get('sub_cmd')
    mode = params.get('mode')
    security = params.get('security')
    
    if sub_cmd is None:
        raise PayloadError("sub_cmd required for PAIRING CONTROL command")
    if mode is None:
        raise PayloadError("mode required for PAIRING CONTROL command")
    if security is None:
        raise PayloadError("security required for PAIRING CONTROL command")
    
    for name, val in [('sub_cmd', sub_cmd), ('mode', mode), ('security', security)]:
        if val < 0 or val > 255:
            raise PayloadError(f"{name} {val} out of range (0-255)")
    
    return [sub_cmd, mode, security]


def build_payload_cmd_18(params: Dict) -> List[int]:
    """
    Command 18: Ping
    Payload: No Payload
    Total: 0 bytes
    """
    # PING has no payload
    return []


def build_payload_cmd_21(params: Dict) -> List[int]:
    """
    Command 21: Apply subsystem
    Payload: [SubsystemID: 1B]
    Total: 1 byte
    """
    subsystem_id = params.get('subsystem_id')
    
    if subsystem_id is None:
        raise PayloadError("subsystem_id required for APPLY SUBSYSTEM command")
    
    if subsystem_id < 0 or subsystem_id > 255:
        raise PayloadError(f"Subsystem ID {subsystem_id} out of range (0-255)")
    
    return [subsystem_id]


def build_payload_cmd_22(params: Dict) -> List[int]:
    """
    Command 22: Apply firmware ext
    Payload: [00] [Count: 1B] [FileID: 2B] [00] [Type: 1B] [Algo: 1B] [Checksum: 4B]
    Total: 11 bytes
    """
    count = params.get('count', 1)
    file_id = params.get('file_id')
    firmware_type = params.get('type', 0)
    algo = params.get('algo', 0)
    checksum = params.get('checksum', 0)
    
    if file_id is None:
        raise PayloadError("file_id required for APPLY FIRMWARE EXT command",
                          needs_rag_lookup=True, param_name="file_name")
    
    for name, val, max_val in [('count', count, 255), ('type', firmware_type, 255), ('algo', algo, 255)]:
        if val < 0 or val > max_val:
            raise PayloadError(f"{name} {val} out of range (0-{max_val})")
    
    payload = [0x00]  # First padding byte
    payload.append(count)
    payload.extend(to_le_2bytes(file_id))
    payload.append(0x00)  # Second padding byte
    payload.append(firmware_type)
    payload.append(algo)
    payload.extend(to_le_4bytes(checksum))
    return payload


# Mapping from command ID to payload builder function
PAYLOAD_BUILDERS = {
    1: build_payload_cmd_01,
    2: build_payload_cmd_02,
    3: build_payload_cmd_03,
    5: build_payload_cmd_05,
    6: build_payload_cmd_06,
    7: build_payload_cmd_07,
    9: build_payload_cmd_09,
    11: build_payload_cmd_11,
    12: build_payload_cmd_12,
    13: build_payload_cmd_13,
    16: build_payload_cmd_16,
    17: build_payload_cmd_17,
    18: build_payload_cmd_18,
    21: build_payload_cmd_21,
    22: build_payload_cmd_22,
}


# ============================================================================
# CONSTRUCT COMMAND FUNCTION (SCENARIO 2)
# ============================================================================

def construct_command(data: Dict) -> Dict:
    """
    Main entry point for Scenario 2 (Construct).
    Builds a complete byte command from command_id and parameters.
    
    Args:
        data: {
            "command_id": int (1-26),
            "parameters": dict with command-specific params
        }
        
    Returns:
        {"result": JSON string with construction result}
    """
    try:
        command_id = data.get('command_id')
        parameters = data.get('parameters', {})
        
        # Validate command_id
        if command_id is None:
            return _error_response("command_id is required")
        
        if command_id not in PRIORITY_COMMANDS:
            return _error_response(
                f"Command {command_id} not supported for construction. "
                f"Supported commands: {sorted(PRIORITY_COMMANDS)}"
            )
        
        # Get command info
        command_info = COMMAND_SPECS.get(command_id, {})
        command_name = command_info.get("name", f"Unknown ({command_id})")
        
        # Build header: [0x08, command_id]
        # 0x08 = Target=0, ACK=1
        bytes_array = [0x08, command_id]
        
        # Get payload builder and build payload
        payload_builder = PAYLOAD_BUILDERS.get(command_id)
        if payload_builder is None:
            return _error_response(f"No payload builder for command {command_id}")
        
        try:
            payload = payload_builder(parameters)
            bytes_array.extend(payload)
        except PayloadError as e:
            if e.needs_rag_lookup:
                return _error_response(
                    str(e),
                    needs_rag_lookup=True,
                    param_name=e.param_name
                )
            return _error_response(str(e))
        
        # Pad to 64 bytes
        while len(bytes_array) < 64:
            bytes_array.append(0x00)
        
        # Format hex display
        hex_display = ' '.join([f'{b:02X}' for b in bytes_array[:16]])
        if len(bytes_array) > 16:
            hex_display += ' ...'
        
        full_hex = ' '.join([f'{b:02X}' for b in bytes_array])
        
        return {
            "result": json.dumps({
                "scenario": "construct",
                "success": True,
                "bytes_array": bytes_array,
                "hex_display": hex_display,
                "full_hex": full_hex,
                "command_id": command_id,
                "command_id_hex": f"0x{command_id:02X}",
                "command_name": command_name,
                "payload_structure": command_info.get("payload", ""),
                "parameters": parameters
            })
        }
        
    except Exception as e:
        return _error_response(f"Unexpected error: {str(e)}")


def _error_response(message: str, needs_rag_lookup: bool = False, param_name: Optional[str] = None) -> Dict:
    """Helper to create error response."""
    return {
        "result": json.dumps({
            "scenario": "construct",
            "success": False,
            "error": message,
            "needs_rag_lookup": needs_rag_lookup,
            "param_name": param_name
        })
    }


# ============================================================================
# PAYLOAD PARSERS FOR PRIORITY COMMANDS (SCENARIO 3 PREPARATION)
# ============================================================================

def parse_payload_cmd_01(payload_bytes: List[int]) -> Dict:
    """
    Command 1: Set property
    Expected: [PropID: 2B] [Value: 4B] = 6 bytes
    """
    if len(payload_bytes) < 6:
        raise PayloadError(
            f"Payload size mismatch: Expected 6 bytes, got {len(payload_bytes)}. "
            f"Structure: [PropID: 2B] [Value: 4B]"
        )
    
    prop_id = from_le_2bytes(payload_bytes[0:2])
    value = from_le_4bytes(payload_bytes[2:6])
    
    return {
        "property_id": prop_id,
        "property_id_hex": f"0x{prop_id:04X}",
        "value": value,
        "value_hex": f"0x{value:08X}",
        "needs_rag_lookup": ["property_id"]
    }


def parse_payload_cmd_02(payload_bytes: List[int]) -> Dict:
    """
    Command 2: Get property
    Expected: [PropID: 2B] = 2 bytes
    """
    if len(payload_bytes) < 2:
        raise PayloadError(
            f"Payload size mismatch: Expected 2 bytes, got {len(payload_bytes)}. "
            f"Structure: [PropID: 2B]"
        )
    
    prop_id = from_le_2bytes(payload_bytes[0:2])
    
    return {
        "property_id": prop_id,
        "property_id_hex": f"0x{prop_id:04X}",
        "needs_rag_lookup": ["property_id"]
    }


def parse_payload_cmd_03(payload_bytes: List[int]) -> Dict:
    """
    Command 3: Get multiple properties
    Expected: [Count: 1B] [PropID1: 2B] [PropID2: 2B]... = 1 + (Count × 2) bytes
    """
    if len(payload_bytes) < 1:
        raise PayloadError(
            f"Payload size mismatch: Expected at least 1 byte for Count, got {len(payload_bytes)}. "
            f"Structure: [Count: 1B] [PropID1: 2B] [PropID2: 2B]..."
        )
    
    count = payload_bytes[0]
    expected_length = 1 + (count * 2)
    
    if len(payload_bytes) < expected_length:
        raise PayloadError(
            f"Payload size mismatch: Expected {expected_length} bytes (1 + {count}×2), got {len(payload_bytes)}. "
            f"Structure: [Count: 1B] [PropID1: 2B] ... [PropID{count}: 2B]"
        )
    
    property_ids = []
    for i in range(count):
        offset = 1 + (i * 2)
        prop_id = from_le_2bytes(payload_bytes[offset:offset+2])
        property_ids.append({
            "property_id": prop_id,
            "property_id_hex": f"0x{prop_id:04X}"
        })
    
    return {
        "count": count,
        "property_ids": property_ids,
        "needs_rag_lookup": ["property_ids"]
    }


def parse_payload_cmd_05(payload_bytes: List[int]) -> Dict:
    """
    Command 5: Unbind buffers
    Expected: [Count: 1B] [BufferIdx1: 1B]... = 1 + Count bytes
    """
    if len(payload_bytes) < 1:
        raise PayloadError(
            f"Payload size mismatch: Expected at least 1 byte for Count, got {len(payload_bytes)}. "
            f"Structure: [Count: 1B] [BufferIdx1: 1B]..."
        )
    
    count = payload_bytes[0]
    expected_length = 1 + count
    
    if len(payload_bytes) < expected_length:
        raise PayloadError(
            f"Payload size mismatch: Expected {expected_length} bytes (1 + {count}), got {len(payload_bytes)}. "
            f"Structure: [Count: 1B] [BufferIdx1: 1B] ... [BufferIdx{count}: 1B]"
        )
    
    buffer_indices = list(payload_bytes[1:1+count])
    
    return {
        "count": count,
        "buffer_indices": buffer_indices
    }


def parse_payload_cmd_06(payload_bytes: List[int]) -> Dict:
    """
    Command 6: Write buffer begin
    Expected: [BufferIdx: 1B] [TotalSize: 4B] [DataChunk...] = 5+ bytes
    """
    if len(payload_bytes) < 5:
        raise PayloadError(
            f"Payload size mismatch: Expected at least 5 bytes, got {len(payload_bytes)}. "
            f"Structure: [BufferIdx: 1B] [TotalSize: 4B] [DataChunk...]"
        )
    
    buffer_idx = payload_bytes[0]
    total_size = from_le_4bytes(payload_bytes[1:5])
    data_chunk = list(payload_bytes[5:]) if len(payload_bytes) > 5 else []
    
    return {
        "buffer_idx": buffer_idx,
        "total_size": total_size,
        "total_size_hex": f"0x{total_size:08X}",
        "data_chunk_length": len(data_chunk)
    }


def parse_payload_cmd_07(payload_bytes: List[int]) -> Dict:
    """
    Command 7: Write buffer
    Expected: [BufferIdx: 1B] [DataChunk...] = 1+ bytes
    """
    if len(payload_bytes) < 1:
        raise PayloadError(
            f"Payload size mismatch: Expected at least 1 byte, got {len(payload_bytes)}. "
            f"Structure: [BufferIdx: 1B] [DataChunk...]"
        )
    
    buffer_idx = payload_bytes[0]
    data_chunk = list(payload_bytes[1:]) if len(payload_bytes) > 1 else []
    
    return {
        "buffer_idx": buffer_idx,
        "data_chunk_length": len(data_chunk)
    }


def parse_payload_cmd_09(payload_bytes: List[int]) -> Dict:
    """
    Command 9: Describe buffer
    Expected: [BufferIdx: 1B] = 1 byte
    """
    if len(payload_bytes) < 1:
        raise PayloadError(
            f"Payload size mismatch: Expected 1 byte, got {len(payload_bytes)}. "
            f"Structure: [BufferIdx: 1B]"
        )
    
    return {
        "buffer_idx": payload_bytes[0]
    }


def parse_payload_cmd_11(payload_bytes: List[int]) -> Dict:
    """
    Command 11: Create file
    Expected: [FileID: 2B] = 2 bytes
    """
    if len(payload_bytes) < 2:
        raise PayloadError(
            f"Payload size mismatch: Expected 2 bytes, got {len(payload_bytes)}. "
            f"Structure: [FileID: 2B]"
        )
    
    file_id = from_le_2bytes(payload_bytes[0:2])
    
    return {
        "file_id": file_id,
        "file_id_hex": f"0x{file_id:04X}",
        "needs_rag_lookup": ["file_id"]
    }


def parse_payload_cmd_12(payload_bytes: List[int]) -> Dict:
    """
    Command 12: Remove file
    Expected: [FileID: 2B] = 2 bytes
    """
    if len(payload_bytes) < 2:
        raise PayloadError(
            f"Payload size mismatch: Expected 2 bytes, got {len(payload_bytes)}. "
            f"Structure: [FileID: 2B]"
        )
    
    file_id = from_le_2bytes(payload_bytes[0:2])
    
    return {
        "file_id": file_id,
        "file_id_hex": f"0x{file_id:04X}",
        "needs_rag_lookup": ["file_id"]
    }


def parse_payload_cmd_13(payload_bytes: List[int]) -> Dict:
    """
    Command 13: Open file
    Expected: [BufferIdx: 1B] [FileID: 2B] = 3 bytes
    """
    if len(payload_bytes) < 3:
        raise PayloadError(
            f"Payload size mismatch: Expected 3 bytes, got {len(payload_bytes)}. "
            f"Structure: [BufferIdx: 1B] [FileID: 2B]"
        )
    
    buffer_idx = payload_bytes[0]
    file_id = from_le_2bytes(payload_bytes[1:3])
    
    return {
        "buffer_idx": buffer_idx,
        "file_id": file_id,
        "file_id_hex": f"0x{file_id:04X}",
        "needs_rag_lookup": ["file_id"]
    }


def parse_payload_cmd_16(payload_bytes: List[int]) -> Dict:
    """
    Command 16: Apply firmware
    Expected: [Count: 1B] [FileID: 2B] [00] [Type: 1B] = 5 bytes
    """
    if len(payload_bytes) < 5:
        raise PayloadError(
            f"Payload size mismatch: Expected 5 bytes, got {len(payload_bytes)}. "
            f"Structure: [Count: 1B] [FileID: 2B] [00] [Type: 1B]"
        )
    
    count = payload_bytes[0]
    file_id = from_le_2bytes(payload_bytes[1:3])
    # payload_bytes[3] is padding (0x00)
    firmware_type = payload_bytes[4]
    
    return {
        "count": count,
        "file_id": file_id,
        "file_id_hex": f"0x{file_id:04X}",
        "type": firmware_type,
        "needs_rag_lookup": ["file_id"]
    }


def parse_payload_cmd_17(payload_bytes: List[int]) -> Dict:
    """
    Command 17: Pairing control
    Expected: [SubCmd: 1B] [Mode: 1B] [Security: 1B] = 3 bytes
    """
    if len(payload_bytes) < 3:
        raise PayloadError(
            f"Payload size mismatch: Expected 3 bytes, got {len(payload_bytes)}. "
            f"Structure: [SubCmd: 1B] [Mode: 1B] [Security: 1B]"
        )
    
    return {
        "sub_cmd": payload_bytes[0],
        "mode": payload_bytes[1],
        "security": payload_bytes[2]
    }


def parse_payload_cmd_18(payload_bytes: List[int]) -> Dict:
    """
    Command 18: Ping
    Expected: No Payload = 0 bytes
    """
    # PING has no payload, but we don't error if there are extra bytes
    # (they would be padding zeros)
    return {}


def parse_payload_cmd_21(payload_bytes: List[int]) -> Dict:
    """
    Command 21: Apply subsystem
    Expected: [SubsystemID: 1B] = 1 byte
    """
    if len(payload_bytes) < 1:
        raise PayloadError(
            f"Payload size mismatch: Expected 1 byte, got {len(payload_bytes)}. "
            f"Structure: [SubsystemID: 1B]"
        )
    
    return {
        "subsystem_id": payload_bytes[0]
    }


def parse_payload_cmd_22(payload_bytes: List[int]) -> Dict:
    """
    Command 22: Apply firmware ext
    Expected: [00] [Count: 1B] [FileID: 2B] [00] [Type: 1B] [Algo: 1B] [Checksum: 4B] = 11 bytes
    """
    if len(payload_bytes) < 11:
        raise PayloadError(
            f"Payload size mismatch: Expected 11 bytes, got {len(payload_bytes)}. "
            f"Structure: [00] [Count: 1B] [FileID: 2B] [00] [Type: 1B] [Algo: 1B] [Checksum: 4B]"
        )
    
    # payload_bytes[0] is padding (0x00)
    count = payload_bytes[1]
    file_id = from_le_2bytes(payload_bytes[2:4])
    # payload_bytes[4] is padding (0x00)
    firmware_type = payload_bytes[5]
    algo = payload_bytes[6]
    checksum = from_le_4bytes(payload_bytes[7:11])
    
    return {
        "count": count,
        "file_id": file_id,
        "file_id_hex": f"0x{file_id:04X}",
        "type": firmware_type,
        "algo": algo,
        "checksum": checksum,
        "checksum_hex": f"0x{checksum:08X}",
        "needs_rag_lookup": ["file_id"]
    }


# Mapping from command ID to payload parser function
PAYLOAD_PARSERS = {
    1: parse_payload_cmd_01,
    2: parse_payload_cmd_02,
    3: parse_payload_cmd_03,
    5: parse_payload_cmd_05,
    6: parse_payload_cmd_06,
    7: parse_payload_cmd_07,
    9: parse_payload_cmd_09,
    11: parse_payload_cmd_11,
    12: parse_payload_cmd_12,
    13: parse_payload_cmd_13,
    16: parse_payload_cmd_16,
    17: parse_payload_cmd_17,
    18: parse_payload_cmd_18,
    21: parse_payload_cmd_21,
    22: parse_payload_cmd_22,
}


# ============================================================================
# DECODE COMMAND FUNCTION (SCENARIO 3)
# ============================================================================

def decode_command(data: Dict) -> Dict:
    """
    Main entry point for Scenario 3 (Decode).
    Parses byte array and explains its meaning.
    
    Args:
        data: {"bytes": [0x08, 0x02, 0x13, 0x00, ...]}
        
    Returns:
        {"result": JSON string with decode result}
    """
    try:
        bytes_array = data.get('bytes', [])
        
        # Validate minimum length
        if len(bytes_array) < 2:
            return _decode_error_response(
                "Invalid byte sequence - minimum 2 bytes required for header",
                received_bytes=bytes_array,
                received_count=len(bytes_array)
            )
        
        # Parse Header Byte 0
        byte_0 = bytes_array[0]
        target_id = byte_0 & 0x07
        ack_flag = (byte_0 >> 3) & 0x01
        
        # Parse Header Byte 1
        byte_1 = bytes_array[1]
        command_id = byte_1 & 0x7F
        
        # Get command info
        command_info = COMMAND_SPECS.get(command_id)
        if command_info is None:
            return _decode_error_response(
                f"Unknown Command ID: 0x{command_id:02X} (decimal: {command_id})",
                received_bytes=bytes_array,
                received_count=len(bytes_array)
            )
        
        command_name = command_info.get("name", f"Unknown ({command_id})")
        payload_structure = command_info.get("payload", "")
        
        # Extract payload bytes (everything after header)
        payload_bytes = bytes_array[2:]
        
        # Parse payload for Priority Commands
        payload_info = {}
        needs_rag_lookup = []
        
        if command_id in PRIORITY_COMMANDS:
            payload_parser = PAYLOAD_PARSERS.get(command_id)
            if payload_parser:
                try:
                    payload_info = payload_parser(payload_bytes)
                    # Extract needs_rag_lookup if present
                    if "needs_rag_lookup" in payload_info:
                        needs_rag_lookup = payload_info.pop("needs_rag_lookup")
                except PayloadError as e:
                    return _validation_error_response(
                        command_id=command_id,
                        command_name=command_name,
                        payload_structure=payload_structure,
                        error_message=str(e),
                        received_bytes=payload_bytes,
                        received_count=len(payload_bytes)
                    )
        else:
            # Non-priority commands: basic info only
            payload_info = {
                "raw_payload_length": len(payload_bytes),
                "note": "Detailed parsing not available for this command"
            }
        
        # Format hex display
        hex_display = ' '.join([f'{b:02X}' for b in bytes_array[:16]])
        if len(bytes_array) > 16:
            hex_display += ' ...'
        
        return {
            "result": json.dumps({
                "scenario": "decode",
                "success": True,
                "hex_display": hex_display,
                "byte_0": byte_0,
                "byte_0_hex": f"0x{byte_0:02X}",
                "target_id": target_id,
                "ack_flag": ack_flag,
                "ack_flag_meaning": "Request Reply" if ack_flag else "No Reply",
                "byte_1": byte_1,
                "byte_1_hex": f"0x{byte_1:02X}",
                "command_id": command_id,
                "command_id_hex": f"0x{command_id:02X}",
                "command_name": command_name,
                "payload_structure": payload_structure,
                "payload": payload_info,
                "needs_rag_lookup": needs_rag_lookup
            })
        }
        
    except Exception as e:
        return _decode_error_response(f"Unexpected error: {str(e)}")


def _decode_error_response(
    message: str,
    received_bytes: Optional[List[int]] = None,
    received_count: Optional[int] = None
) -> Dict:
    """Helper to create decode error response."""
    error_data = {
        "scenario": "decode",
        "success": False,
        "error": message
    }
    
    if received_bytes is not None:
        error_data["received_bytes"] = received_bytes
        error_data["received_bytes_hex"] = ' '.join([f'{b:02X}' for b in received_bytes[:16]])
    
    if received_count is not None:
        error_data["received_count"] = received_count
    
    return {"result": json.dumps(error_data)}


def _validation_error_response(
    command_id: int,
    command_name: str,
    payload_structure: str,
    error_message: str,
    received_bytes: List[int],
    received_count: int
) -> Dict:
    """Helper to create detailed validation error response."""
    return {
        "result": json.dumps({
            "scenario": "decode",
            "success": False,
            "error": error_message,
            "command_id": command_id,
            "command_id_hex": f"0x{command_id:02X}",
            "command_name": command_name,
            "expected_structure": payload_structure,
            "received_bytes": received_bytes,
            "received_bytes_hex": ' '.join([f'{b:02X}' for b in received_bytes[:16]]),
            "received_count": received_count
        })
    }


# ============================================================================
# MAIN FUNCTION FOR DIFY CODE EXECUTOR
# ============================================================================

def main(json_data: Dict) -> Dict:
    """
    Main entry point for DIFY Code Executor.
    Routes to construct_command() or decode_command() based on scenario.
    
    Args:
        json_data: Input from LLM Parser structured output
            - For construct: {"scenario": "construct", "command_id": X, "parameters": {...}}
            - For decode: {"scenario": "decode", "bytes": [...]}
            
    Returns:
        {"result": JSON string with operation result}
    """
    try:
        scenario = json_data.get('scenario')
        
        if scenario == 'construct':
            # Extract command_id and parameters for construct
            command_id = json_data.get('command_id')
            parameters = json_data.get('parameters', {})
            
            # Also check for flat structure (command_id at root level)
            if command_id is None:
                command_id = json_data.get('command_type')
            
            return construct_command({
                "command_id": command_id,
                "parameters": parameters
            })
            
        elif scenario == 'decode':
            return decode_command(json_data)
            
        else:
            return {
                "result": json.dumps({
                    "scenario": "unknown",
                    "success": False,
                    "error": f"Unknown scenario: {scenario}. Expected 'construct' or 'decode'."
                })
            }
            
    except Exception as e:
        return {
            "result": json.dumps({
                "scenario": "error",
                "success": False,
                "error": f"Unexpected error in main: {str(e)}"
            })
        }


# ============================================================================
# TESTING & VERIFICATION
# ============================================================================

def test_little_endian_helpers():
    """Test all Little-Endian conversion functions."""
    print("Testing Little-Endian Helpers...")
    
    # Test to_le_2bytes
    assert to_le_2bytes(19) == [0x13, 0x00], "Failed: to_le_2bytes(19)"
    assert to_le_2bytes(256) == [0x00, 0x01], "Failed: to_le_2bytes(256)"
    assert to_le_2bytes(65535) == [0xFF, 0xFF], "Failed: to_le_2bytes(65535)"
    assert to_le_2bytes(0) == [0x00, 0x00], "Failed: to_le_2bytes(0)"
    print("✓ to_le_2bytes passed")
    
    # Test to_le_4bytes
    assert to_le_4bytes(3) == [0x03, 0x00, 0x00, 0x00], "Failed: to_le_4bytes(3)"
    assert to_le_4bytes(256) == [0x00, 0x01, 0x00, 0x00], "Failed: to_le_4bytes(256)"
    assert to_le_4bytes(0) == [0x00, 0x00, 0x00, 0x00], "Failed: to_le_4bytes(0)"
    print("✓ to_le_4bytes passed")
    
    # Test from_le_2bytes
    assert from_le_2bytes([0x13, 0x00]) == 19, "Failed: from_le_2bytes([0x13, 0x00])"
    assert from_le_2bytes([0x00, 0x01]) == 256, "Failed: from_le_2bytes([0x00, 0x01])"
    assert from_le_2bytes([0xFF, 0xFF]) == 65535, "Failed: from_le_2bytes([0xFF, 0xFF])"
    print("✓ from_le_2bytes passed")
    
    # Test from_le_4bytes
    assert from_le_4bytes([0x03, 0x00, 0x00, 0x00]) == 3, "Failed: from_le_4bytes([0x03, 0x00, 0x00, 0x00])"
    assert from_le_4bytes([0x00, 0x01, 0x00, 0x00]) == 256, "Failed: from_le_4bytes([0x00, 0x01, 0x00, 0x00])"
    print("✓ from_le_4bytes passed")
    
    # Test round-trip for 2 bytes
    test_values_2b = [0, 1, 19, 255, 256, 1000, 65535]
    for val in test_values_2b:
        assert from_le_2bytes(to_le_2bytes(val)) == val, f"Failed round-trip for {val}"
    print("✓ 2-byte round-trip passed")
    
    # Test round-trip for 4 bytes
    test_values_4b = [0, 1, 3, 255, 256, 1000, 65535, 65536, 1000000, 4294967295]
    for val in test_values_4b:
        assert from_le_4bytes(to_le_4bytes(val)) == val, f"Failed round-trip for {val}"
    print("✓ 4-byte round-trip passed")
    
    # Test error handling
    try:
        to_le_2bytes(65536)  # Out of range
        assert False, "Should have raised ValueError"
    except ValueError:
        print("✓ to_le_2bytes error handling passed")
    
    try:
        to_le_4bytes(4294967296)  # Out of range
        assert False, "Should have raised ValueError"
    except ValueError:
        print("✓ to_le_4bytes error handling passed")
    
    print("\n✅ All Little-Endian tests passed!\n")


def test_command_specs():
    """Test command specifications."""
    print("Testing Command Specifications...")
    
    # Test PRIORITY_COMMANDS
    assert len(PRIORITY_COMMANDS) == 15, f"Expected 15 priority commands, got {len(PRIORITY_COMMANDS)}"
    assert 1 in PRIORITY_COMMANDS, "Command 1 should be priority"
    assert 2 in PRIORITY_COMMANDS, "Command 2 should be priority"
    assert 18 in PRIORITY_COMMANDS, "Command 18 should be priority"
    assert 4 not in PRIORITY_COMMANDS, "Command 4 should not be priority"
    print("✓ PRIORITY_COMMANDS correct")
    
    # Test COMMAND_SPECS
    assert len(COMMAND_SPECS) == 26, f"Expected 26 commands, got {len(COMMAND_SPECS)}"
    assert COMMAND_SPECS[1]["name"] == "Set property", "Command 1 name incorrect"
    assert COMMAND_SPECS[2]["name"] == "Get property", "Command 2 name incorrect"
    assert COMMAND_SPECS[18]["name"] == "Ping", "Command 18 name incorrect"
    print("✓ COMMAND_SPECS correct")
    
    # Test PayloadError
    try:
        raise PayloadError("Test error", needs_rag_lookup=True, param_name="property_name")
    except PayloadError as e:
        assert str(e) == "Test error", "PayloadError message incorrect"
        assert e.needs_rag_lookup == True, "PayloadError needs_rag_lookup incorrect"
        assert e.param_name == "property_name", "PayloadError param_name incorrect"
    print("✓ PayloadError works correctly")
    
    print("\n✅ All Command Spec tests passed!\n")


def test_payload_builders():
    """Test all payload builder functions."""
    print("Testing Payload Builders...")
    
    # Test Command 1: SET property
    # SET brightness (Property 2) to 500
    payload = build_payload_cmd_01({"property_id": 2, "value": 500})
    assert payload == [0x02, 0x00, 0xF4, 0x01, 0x00, 0x00], f"CMD 1 failed: {payload}"
    assert len(payload) == 6, "CMD 1 should be 6 bytes"
    print("✓ Command 1 (SET property) passed")
    
    # Test Command 2: GET property
    # GET firmware version (Property 19)
    payload = build_payload_cmd_02({"property_id": 19})
    assert payload == [0x13, 0x00], f"CMD 2 failed: {payload}"
    assert len(payload) == 2, "CMD 2 should be 2 bytes"
    print("✓ Command 2 (GET property) passed")
    
    # Test Command 3: GET multiple properties
    # GET properties 19, 2, 1
    payload = build_payload_cmd_03({"property_ids": [19, 2, 1]})
    assert payload == [0x03, 0x13, 0x00, 0x02, 0x00, 0x01, 0x00], f"CMD 3 failed: {payload}"
    assert len(payload) == 7, "CMD 3 with 3 props should be 7 bytes"
    print("✓ Command 3 (GET multiple properties) passed")
    
    # Test Command 5: Unbind buffers
    payload = build_payload_cmd_05({"buffer_indices": [0, 1, 2]})
    assert payload == [0x03, 0x00, 0x01, 0x02], f"CMD 5 failed: {payload}"
    assert len(payload) == 4, "CMD 5 with 3 buffers should be 4 bytes"
    print("✓ Command 5 (Unbind buffers) passed")
    
    # Test Command 6: Write buffer begin
    payload = build_payload_cmd_06({"buffer_idx": 0, "total_size": 1024})
    assert payload == [0x00, 0x00, 0x04, 0x00, 0x00], f"CMD 6 failed: {payload}"
    assert len(payload) == 5, "CMD 6 without data should be 5 bytes"
    print("✓ Command 6 (Write buffer begin) passed")
    
    # Test Command 7: Write buffer
    payload = build_payload_cmd_07({"buffer_idx": 0, "data_chunk": [0xAA, 0xBB]})
    assert payload == [0x00, 0xAA, 0xBB], f"CMD 7 failed: {payload}"
    assert len(payload) == 3, "CMD 7 with 2 data bytes should be 3 bytes"
    print("✓ Command 7 (Write buffer) passed")
    
    # Test Command 9: Describe buffer
    payload = build_payload_cmd_09({"buffer_idx": 1})
    assert payload == [0x01], f"CMD 9 failed: {payload}"
    assert len(payload) == 1, "CMD 9 should be 1 byte"
    print("✓ Command 9 (Describe buffer) passed")
    
    # Test Command 11: Create file
    # Create file 18 (Secondary chip firmware)
    payload = build_payload_cmd_11({"file_id": 18})
    assert payload == [0x12, 0x00], f"CMD 11 failed: {payload}"
    assert len(payload) == 2, "CMD 11 should be 2 bytes"
    print("✓ Command 11 (Create file) passed")
    
    # Test Command 12: Remove file
    payload = build_payload_cmd_12({"file_id": 18})
    assert payload == [0x12, 0x00], f"CMD 12 failed: {payload}"
    assert len(payload) == 2, "CMD 12 should be 2 bytes"
    print("✓ Command 12 (Remove file) passed")
    
    # Test Command 13: Open file
    # Open file 18 in buffer 0
    payload = build_payload_cmd_13({"buffer_idx": 0, "file_id": 18})
    assert payload == [0x00, 0x12, 0x00], f"CMD 13 failed: {payload}"
    assert len(payload) == 3, "CMD 13 should be 3 bytes"
    print("✓ Command 13 (Open file) passed")
    
    # Test Command 16: Apply firmware
    payload = build_payload_cmd_16({"count": 1, "file_id": 3, "type": 0})
    assert payload == [0x01, 0x03, 0x00, 0x00, 0x00], f"CMD 16 failed: {payload}"
    assert len(payload) == 5, "CMD 16 should be 5 bytes"
    print("✓ Command 16 (Apply firmware) passed")
    
    # Test Command 17: Pairing control
    payload = build_payload_cmd_17({"sub_cmd": 1, "mode": 2, "security": 1})
    assert payload == [0x01, 0x02, 0x01], f"CMD 17 failed: {payload}"
    assert len(payload) == 3, "CMD 17 should be 3 bytes"
    print("✓ Command 17 (Pairing control) passed")
    
    # Test Command 18: Ping
    payload = build_payload_cmd_18({})
    assert payload == [], f"CMD 18 failed: {payload}"
    assert len(payload) == 0, "CMD 18 should be 0 bytes"
    print("✓ Command 18 (Ping) passed")
    
    # Test Command 21: Apply subsystem
    payload = build_payload_cmd_21({"subsystem_id": 5})
    assert payload == [0x05], f"CMD 21 failed: {payload}"
    assert len(payload) == 1, "CMD 21 should be 1 byte"
    print("✓ Command 21 (Apply subsystem) passed")
    
    # Test Command 22: Apply firmware ext
    payload = build_payload_cmd_22({"count": 1, "file_id": 3, "type": 0, "algo": 1, "checksum": 0x12345678})
    expected = [0x00, 0x01, 0x03, 0x00, 0x00, 0x00, 0x01, 0x78, 0x56, 0x34, 0x12]
    assert payload == expected, f"CMD 22 failed: {payload}"
    assert len(payload) == 11, "CMD 22 should be 11 bytes"
    print("✓ Command 22 (Apply firmware ext) passed")
    
    # Test PAYLOAD_BUILDERS mapping
    assert len(PAYLOAD_BUILDERS) == 15, f"Expected 15 builders, got {len(PAYLOAD_BUILDERS)}"
    for cmd_id in PRIORITY_COMMANDS:
        assert cmd_id in PAYLOAD_BUILDERS, f"Missing builder for command {cmd_id}"
    print("✓ PAYLOAD_BUILDERS mapping complete")
    
    # Test error handling - missing required params
    try:
        build_payload_cmd_01({"property_id": 1})  # Missing value
        assert False, "Should have raised PayloadError"
    except PayloadError as e:
        assert "value required" in str(e)
    print("✓ Error handling for missing params passed")
    
    # Test RAG lookup signal
    try:
        build_payload_cmd_02({})  # Missing property_id
    except PayloadError as e:
        assert e.needs_rag_lookup == True
        assert e.param_name == "property_name"
    print("✓ RAG lookup signal passed")
    
    print("\n✅ All Payload Builder tests passed!\n")


def test_construct_command():
    """Test construct_command function."""
    print("Testing construct_command...")
    
    # Test Command 2: GET firmware version (Property 19)
    result = construct_command({
        "command_id": 2,
        "parameters": {"property_id": 19}
    })
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "CMD 2 construct failed"
    assert result_data["bytes_array"][0] == 0x08, "Header byte 0 should be 0x08"
    assert result_data["bytes_array"][1] == 0x02, "Header byte 1 should be 0x02"
    assert result_data["bytes_array"][2] == 0x13, "PropID LSB should be 0x13"
    assert result_data["bytes_array"][3] == 0x00, "PropID MSB should be 0x00"
    assert len(result_data["bytes_array"]) == 64, "Should be padded to 64 bytes"
    print("✓ Command 2 (GET property) construct passed")
    
    # Test Command 1: SET brightness (Property 2) to 500
    result = construct_command({
        "command_id": 1,
        "parameters": {"property_id": 2, "value": 500}
    })
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "CMD 1 construct failed"
    assert result_data["bytes_array"][0] == 0x08, "Header byte 0"
    assert result_data["bytes_array"][1] == 0x01, "Header byte 1"
    assert result_data["bytes_array"][2] == 0x02, "PropID LSB"
    assert result_data["bytes_array"][3] == 0x00, "PropID MSB"
    assert result_data["bytes_array"][4] == 0xF4, "Value byte 0"
    assert result_data["bytes_array"][5] == 0x01, "Value byte 1"
    print("✓ Command 1 (SET property) construct passed")
    
    # Test Command 18: PING (no payload)
    result = construct_command({
        "command_id": 18,
        "parameters": {}
    })
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "CMD 18 construct failed"
    assert result_data["bytes_array"][0] == 0x08, "Header byte 0"
    assert result_data["bytes_array"][1] == 0x12, "Header byte 1 (18 = 0x12)"
    assert result_data["bytes_array"][2] == 0x00, "First padding byte"
    print("✓ Command 18 (PING) construct passed")
    
    # Test Command 13: Open file 18 in buffer 0
    result = construct_command({
        "command_id": 13,
        "parameters": {"buffer_idx": 0, "file_id": 18}
    })
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "CMD 13 construct failed"
    assert result_data["bytes_array"][1] == 0x0D, "Header byte 1 (13 = 0x0D)"
    assert result_data["bytes_array"][2] == 0x00, "BufferIdx"
    assert result_data["bytes_array"][3] == 0x12, "FileID LSB (18 = 0x12)"
    assert result_data["bytes_array"][4] == 0x00, "FileID MSB"
    print("✓ Command 13 (Open file) construct passed")
    
    # Test error: unsupported command
    result = construct_command({
        "command_id": 4,  # Test command - not in PRIORITY_COMMANDS
        "parameters": {}
    })
    result_data = json.loads(result["result"])
    assert result_data["success"] == False, "Should fail for unsupported command"
    assert "not supported" in result_data["error"], "Error message should mention not supported"
    print("✓ Unsupported command error passed")
    
    # Test error: missing required param
    result = construct_command({
        "command_id": 2,
        "parameters": {}  # Missing property_id
    })
    result_data = json.loads(result["result"])
    assert result_data["success"] == False, "Should fail for missing param"
    assert result_data["needs_rag_lookup"] == True, "Should signal RAG lookup"
    print("✓ Missing param error with RAG signal passed")
    
    print("\n✅ All construct_command tests passed!\n")


def test_payload_parsers():
    """Test all payload parser functions."""
    print("Testing Payload Parsers...")
    
    # Test Command 1: SET property
    parsed = parse_payload_cmd_01([0x02, 0x00, 0xF4, 0x01, 0x00, 0x00])
    assert parsed["property_id"] == 2, "CMD 1 property_id"
    assert parsed["value"] == 500, "CMD 1 value"
    print("✓ Command 1 parser passed")
    
    # Test Command 2: GET property
    parsed = parse_payload_cmd_02([0x13, 0x00])
    assert parsed["property_id"] == 19, "CMD 2 property_id"
    print("✓ Command 2 parser passed")
    
    # Test Command 3: GET multiple properties
    parsed = parse_payload_cmd_03([0x03, 0x13, 0x00, 0x02, 0x00, 0x01, 0x00])
    assert parsed["count"] == 3, "CMD 3 count"
    assert len(parsed["property_ids"]) == 3, "CMD 3 property_ids length"
    assert parsed["property_ids"][0]["property_id"] == 19, "CMD 3 first prop"
    print("✓ Command 3 parser passed")
    
    # Test Command 9: Describe buffer
    parsed = parse_payload_cmd_09([0x01])
    assert parsed["buffer_idx"] == 1, "CMD 9 buffer_idx"
    print("✓ Command 9 parser passed")
    
    # Test Command 13: Open file
    parsed = parse_payload_cmd_13([0x00, 0x12, 0x00])
    assert parsed["buffer_idx"] == 0, "CMD 13 buffer_idx"
    assert parsed["file_id"] == 18, "CMD 13 file_id"
    print("✓ Command 13 parser passed")
    
    # Test Command 18: Ping (no payload)
    parsed = parse_payload_cmd_18([])
    assert parsed == {}, "CMD 18 should return empty dict"
    print("✓ Command 18 parser passed")
    
    # Test Command 22: Apply firmware ext
    parsed = parse_payload_cmd_22([0x00, 0x01, 0x03, 0x00, 0x00, 0x00, 0x01, 0x78, 0x56, 0x34, 0x12])
    assert parsed["count"] == 1, "CMD 22 count"
    assert parsed["file_id"] == 3, "CMD 22 file_id"
    assert parsed["checksum"] == 0x12345678, "CMD 22 checksum"
    print("✓ Command 22 parser passed")
    
    # Test PAYLOAD_PARSERS mapping
    assert len(PAYLOAD_PARSERS) == 15, f"Expected 15 parsers, got {len(PAYLOAD_PARSERS)}"
    print("✓ PAYLOAD_PARSERS mapping complete")
    
    # Test error: payload too short
    try:
        parse_payload_cmd_02([0x13])  # Only 1 byte, need 2
        assert False, "Should have raised PayloadError"
    except PayloadError as e:
        assert "Payload size mismatch" in str(e), "Error should mention size mismatch"
        assert "Expected 2 bytes" in str(e), "Error should mention expected size"
    print("✓ Payload size validation passed")
    
    print("\n✅ All Payload Parser tests passed!\n")


def test_round_trip():
    """Test round-trip: construct → parse should return same values."""
    print("Testing Round-Trip (Construct → Parse)...")
    
    # Test Command 2: GET property
    original_params = {"property_id": 19}
    result = construct_command({"command_id": 2, "parameters": original_params})
    result_data = json.loads(result["result"])
    payload_bytes = result_data["bytes_array"][2:]  # Skip header
    parsed = parse_payload_cmd_02(payload_bytes)
    assert parsed["property_id"] == original_params["property_id"], "Round-trip CMD 2 failed"
    print("✓ Command 2 round-trip passed")
    
    # Test Command 1: SET property
    original_params = {"property_id": 2, "value": 500}
    result = construct_command({"command_id": 1, "parameters": original_params})
    result_data = json.loads(result["result"])
    payload_bytes = result_data["bytes_array"][2:]
    parsed = parse_payload_cmd_01(payload_bytes)
    assert parsed["property_id"] == original_params["property_id"], "Round-trip CMD 1 prop failed"
    assert parsed["value"] == original_params["value"], "Round-trip CMD 1 value failed"
    print("✓ Command 1 round-trip passed")
    
    # Test Command 13: Open file
    original_params = {"buffer_idx": 0, "file_id": 18}
    result = construct_command({"command_id": 13, "parameters": original_params})
    result_data = json.loads(result["result"])
    payload_bytes = result_data["bytes_array"][2:]
    parsed = parse_payload_cmd_13(payload_bytes)
    assert parsed["buffer_idx"] == original_params["buffer_idx"], "Round-trip CMD 13 buffer failed"
    assert parsed["file_id"] == original_params["file_id"], "Round-trip CMD 13 file failed"
    print("✓ Command 13 round-trip passed")
    
    print("\n✅ All Round-Trip tests passed!\n")


def test_decode_command():
    """Test decode_command function."""
    print("Testing decode_command...")
    
    # Test Command 2: GET firmware version (Property 19)
    result = decode_command({"bytes": [0x08, 0x02, 0x13, 0x00]})
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "CMD 2 decode failed"
    assert result_data["command_id"] == 2, "Command ID should be 2"
    assert result_data["command_name"] == "Get property", "Command name mismatch"
    assert result_data["target_id"] == 0, "Target ID should be 0"
    assert result_data["ack_flag"] == 1, "ACK flag should be 1"
    assert result_data["payload"]["property_id"] == 19, "Property ID should be 19"
    print("✓ Command 2 (GET property) decode passed")
    
    # Test Command 1: SET brightness (Property 2) to 500
    result = decode_command({"bytes": [0x08, 0x01, 0x02, 0x00, 0xF4, 0x01, 0x00, 0x00]})
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "CMD 1 decode failed"
    assert result_data["command_id"] == 1, "Command ID should be 1"
    assert result_data["payload"]["property_id"] == 2, "Property ID should be 2"
    assert result_data["payload"]["value"] == 500, "Value should be 500"
    print("✓ Command 1 (SET property) decode passed")
    
    # Test Command 18: PING
    result = decode_command({"bytes": [0x08, 0x12]})
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "CMD 18 decode failed"
    assert result_data["command_id"] == 18, "Command ID should be 18"
    assert result_data["command_name"] == "Ping", "Command name should be Ping"
    print("✓ Command 18 (PING) decode passed")
    
    # Test Command 13: Open file 18 in buffer 0
    result = decode_command({"bytes": [0x08, 0x0D, 0x00, 0x12, 0x00]})
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "CMD 13 decode failed"
    assert result_data["command_id"] == 13, "Command ID should be 13"
    assert result_data["payload"]["buffer_idx"] == 0, "Buffer idx should be 0"
    assert result_data["payload"]["file_id"] == 18, "File ID should be 18"
    print("✓ Command 13 (Open file) decode passed")
    
    # Test error: too few bytes
    result = decode_command({"bytes": [0x08]})
    result_data = json.loads(result["result"])
    assert result_data["success"] == False, "Should fail for too few bytes"
    assert "minimum 2 bytes" in result_data["error"], "Error should mention minimum bytes"
    print("✓ Too few bytes error passed")
    
    # Test error: unknown command
    result = decode_command({"bytes": [0x08, 0x1B]})  # Command 27 doesn't exist
    result_data = json.loads(result["result"])
    assert result_data["success"] == False, "Should fail for unknown command"
    assert "Unknown Command ID" in result_data["error"], "Error should mention unknown command"
    print("✓ Unknown command error passed")
    
    # Test error: payload size mismatch
    result = decode_command({"bytes": [0x08, 0x02, 0x13]})  # GET needs 2 bytes, only 1
    result_data = json.loads(result["result"])
    assert result_data["success"] == False, "Should fail for payload mismatch"
    assert "Payload size mismatch" in result_data["error"], "Error should mention size mismatch"
    assert result_data["expected_structure"] == "[PropID: 2B]", "Should show expected structure"
    print("✓ Payload size mismatch error passed")
    
    print("\n✅ All decode_command tests passed!\n")


def test_main_function():
    """Test main() routing function."""
    print("Testing main() function...")
    
    # Test construct scenario
    result = main({
        "scenario": "construct",
        "command_id": 2,
        "parameters": {"property_id": 19}
    })
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "Construct via main failed"
    assert result_data["scenario"] == "construct", "Scenario should be construct"
    print("✓ main() construct routing passed")
    
    # Test decode scenario
    result = main({
        "scenario": "decode",
        "bytes": [0x08, 0x02, 0x13, 0x00]
    })
    result_data = json.loads(result["result"])
    assert result_data["success"] == True, "Decode via main failed"
    assert result_data["scenario"] == "decode", "Scenario should be decode"
    print("✓ main() decode routing passed")
    
    # Test unknown scenario
    result = main({"scenario": "unknown_scenario"})
    result_data = json.loads(result["result"])
    assert result_data["success"] == False, "Should fail for unknown scenario"
    assert "Unknown scenario" in result_data["error"], "Error should mention unknown scenario"
    print("✓ main() unknown scenario error passed")
    
    print("\n✅ All main() tests passed!\n")


def test_full_round_trip():
    """Test complete round-trip: construct → decode → same values."""
    print("Testing Full Round-Trip (Construct → Decode)...")
    
    # Test Command 2: GET property
    construct_result = main({
        "scenario": "construct",
        "command_id": 2,
        "parameters": {"property_id": 19}
    })
    construct_data = json.loads(construct_result["result"])
    
    decode_result = main({
        "scenario": "decode",
        "bytes": construct_data["bytes_array"]
    })
    decode_data = json.loads(decode_result["result"])
    
    assert decode_data["command_id"] == 2, "Round-trip command_id mismatch"
    assert decode_data["payload"]["property_id"] == 19, "Round-trip property_id mismatch"
    print("✓ Command 2 full round-trip passed")
    
    # Test Command 1: SET property
    construct_result = main({
        "scenario": "construct",
        "command_id": 1,
        "parameters": {"property_id": 2, "value": 500}
    })
    construct_data = json.loads(construct_result["result"])
    
    decode_result = main({
        "scenario": "decode",
        "bytes": construct_data["bytes_array"]
    })
    decode_data = json.loads(decode_result["result"])
    
    assert decode_data["command_id"] == 1, "Round-trip command_id mismatch"
    assert decode_data["payload"]["property_id"] == 2, "Round-trip property_id mismatch"
    assert decode_data["payload"]["value"] == 500, "Round-trip value mismatch"
    print("✓ Command 1 full round-trip passed")
    
    # Test Command 13: Open file
    construct_result = main({
        "scenario": "construct",
        "command_id": 13,
        "parameters": {"buffer_idx": 0, "file_id": 18}
    })
    construct_data = json.loads(construct_result["result"])
    
    decode_result = main({
        "scenario": "decode",
        "bytes": construct_data["bytes_array"]
    })
    decode_data = json.loads(decode_result["result"])
    
    assert decode_data["command_id"] == 13, "Round-trip command_id mismatch"
    assert decode_data["payload"]["buffer_idx"] == 0, "Round-trip buffer_idx mismatch"
    assert decode_data["payload"]["file_id"] == 18, "Round-trip file_id mismatch"
    print("✓ Command 13 full round-trip passed")
    
    print("\n✅ All Full Round-Trip tests passed!\n")


if __name__ == "__main__":
    test_little_endian_helpers()
    test_command_specs()
    test_payload_builders()
    test_construct_command()
    test_payload_parsers()
    test_round_trip()
    test_decode_command()
    test_main_function()
    test_full_round_trip()
    print("=" * 60)
    print("PHASE 1, 2, 3 & 4 COMPLETE: All tests passed!")
    print("=" * 60)
