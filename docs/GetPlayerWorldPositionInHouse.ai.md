+++
title = "GetPlayerWorldPositionInHouse"
api_version = "101051"
category = "General"
+++

# GetPlayerWorldPositionInHouse

Returns the player's world position and camera rotation within the current house.

## Signature

```lua
GetPlayerWorldPositionInHouse()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | integer | The world X coordinate. |
| worldY | integer | The world Y coordinate. |
| worldZ | integer | The world Z coordinate. |
| rotationRadians | number | The player's camera rotation in radians. |

## Example

```lua
local playerWorldX, playerWorldY, playerWorldZ = GetPlayerWorldPositionInHouse()
