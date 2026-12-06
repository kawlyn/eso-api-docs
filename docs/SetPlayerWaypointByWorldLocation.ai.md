+++
title = "SetPlayerWaypointByWorldLocation"
api_version = "101051"
category = "General"
+++

# SetPlayerWaypointByWorldLocation

Sets the player's active waypoint to the specified world coordinates.

## Signature

```lua
SetPlayerWaypointByWorldLocation(worldX, worldY, worldZ)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | integer | The world X coordinate. |
| worldY | integer | The world Y coordinate. |
| worldZ | integer | The world Z coordinate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the waypoint was successfully set, otherwise false. |

## Example

```lua
local worldX, worldY, worldZ = HousingEditorGetFurnitureWorldPosition(furnitureId)
if SetPlayerWaypointByWorldLocation(worldX, worldY, worldZ) then
    -- Waypoint set successfully
end
