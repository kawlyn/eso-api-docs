+++
title = "GetNumMapLocationTooltipLines"
api_version = "101051"
category = "General"
+++

# GetNumMapLocationTooltipLines

Returns the number of tooltip lines associated with a specific map location index.

## Signature

```lua
GetNumMapLocationTooltipLines(locationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the map location. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLines | integer | The number of tooltip lines for the specified map location. |

## Example

```lua
local numTooltipLines = GetNumMapLocationTooltipLines(locationIndex)
if(numTooltipLines == 0) then
    return false
end
