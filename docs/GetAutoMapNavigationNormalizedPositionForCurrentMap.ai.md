+++
title = "GetAutoMapNavigationNormalizedPositionForCurrentMap"
api_version = "101051"
category = "General"
+++

# GetAutoMapNavigationNormalizedPositionForCurrentMap

Returns the normalized X and Y coordinates for the current map's auto-navigation target.

## Signature

```lua
GetAutoMapNavigationNormalizedPositionForCurrentMap()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate. |
| normalizedY | number | The normalized Y coordinate. |

## Example

```lua
local normalizedX, normalizedY = GetAutoMapNavigationNormalizedPositionForCurrentMap()
g_mapPinManager:CreatePin(MAP_PIN_TYPE_AUTO_MAP_NAVIGATION_PING, "pings", normalizedX, normalizedY)
