+++
title = "PingMap"
api_version = "101051"
category = "General"
+++

# PingMap

Displays a ping on the map at a specific normalized coordinate with a specified pin type and map display type.

## Signature

```lua
PingMap(*[MapDisplayPinType|#MapDisplayPinType]* _pingType_, *[MapDisplayType|#MapDisplayType]* _mapDisplayType_, *number* _normalizedX_, *number* _normalizedZ_, *object* _mapDisplay_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pingType | [MapDisplayPinType|#MapDisplayPinType] | The type of pin to display on the map. |
| mapDisplayType | [MapDisplayType|#MapDisplayType] | The type of map display to use. |
| normalizedX | number | The normalized X coordinate on the map. |
| normalizedZ | number | The normalized Z coordinate on the map. |
| mapDisplay | object | The map display object to use. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local x, y = NormalizePreferredMousePositionToMap()
PingMap(MAP_PIN_TYPE_RALLY_POINT, MAP_TYPE_LOCATION_CENTERED, x, y)
