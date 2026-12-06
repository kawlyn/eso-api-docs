+++
title = "GetMapPlayerWaypoint"
api_version = "101051"
category = "General"
+++

# GetMapPlayerWaypoint

Retrieves the normalized coordinates of the player's waypoint on the map.

## Signature

```lua
GetMapPlayerWaypoint()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| | | |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate of the player's waypoint. |
| normalizedY | number | The normalized Y coordinate of the player's waypoint. |

## Example

```lua
local x, y = GetMapPlayerWaypoint()
if x ~= 0 and y ~= 0 then
    -- Use coordinates for pin creation
end
