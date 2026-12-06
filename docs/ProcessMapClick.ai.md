+++
title = "ProcessMapClick"
api_version = "101051"
category = "General"
+++

# ProcessMapClick

Processes a click on the map interface using normalized coordinates and returns a result code indicating whether the map changed.

## Signature

```lua
ProcessMapClick(number normalizedClickX, number normalizedClickY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedClickX | number | The normalized X coordinate of the click on the map. |
| normalizedClickY | number | The normalized Y coordinate of the click on the map. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | [SetMapResultCode|#SetMapResultCode] | A result code indicating the outcome of the map click. |

## Example

```lua
local result = ProcessMapClick(0.5, 0.5)
if result == SET_MAP_RESULT_MAP_CHANGED then
    -- Handle map change
end
