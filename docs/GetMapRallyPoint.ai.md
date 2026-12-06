+++
title = "GetMapRallyPoint"
api_version = "101051"
category = "General"
+++

# GetMapRallyPoint

Returns the normalized X and Y coordinates of the rally point on the world map.

## Signature

```lua
GetMapRallyPoint()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate of the rally point. |
| normalizedY | number | The normalized Y coordinate of the rally point. |

## Example

```lua
local x, y = GetMapRallyPoint()

if x ~= 0 and y ~= 0 then
    g_mapPinManager:CreatePin(MAP_PIN_TYPE_RALLY_POINT, "rally", x, y)
end
