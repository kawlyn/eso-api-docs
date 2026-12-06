+++
title = "GetKillLocationPinInfo"
api_version = "101051"
category = "General"
+++

# GetKillLocationPinInfo

Retrieves the pin type and normalized coordinates for a specific kill location pin on the world map.

## Signature

```lua
GetKillLocationPinInfo(index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the kill location pin. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | integer | The type of the pin. |
| normalizedX | number | The normalized X coordinate of the pin. |
| normalizedY | number | The normalized Y coordinate of the pin. |

## Example

```lua
local pinType, normalizedX, normalizedY = GetKillLocationPinInfo(1)
