+++
title = "GetMapLocationTooltipHeader"
api_version = "101051"
category = "General"
+++

# GetMapLocationTooltipHeader

Retrieves the header text string for a map location tooltip.

## Signature

```lua
GetMapLocationTooltipHeader(*luaindex* _locationIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the map location. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| header | string | The header text string for the map location tooltip. |

## Example

```lua
local locationIndex = 1
local headerText = GetMapLocationTooltipHeader(locationIndex)
if headerText ~= "" then
    print("Header found: " .. headerText)
end
