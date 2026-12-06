+++
title = "SetMapFloor"
api_version = "101051"
category = "General"
+++

# SetMapFloor

Sets the current floor index for the map and returns a result code indicating if the map changed.

## Signature

```lua
SetMapFloor(luaindex desiredFloorIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| desiredFloorIndex | luaindex | The index of the desired floor to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | [SetMapResultCode|#SetMapResultCode] | A result code indicating the outcome of the floor change. |

## Example

```lua
local currentFloor = GetMapFloorInfo()
if SetMapFloor(currentFloor + 1) == SET_MAP_RESULT_MAP_CHANGED then
    -- Handle map change
end
