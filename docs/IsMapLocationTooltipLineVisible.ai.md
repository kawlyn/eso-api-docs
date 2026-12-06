+++
title = "IsMapLocationTooltipLineVisible"
api_version = "101051"
category = "General"
+++

# IsMapLocationTooltipLineVisible

Checks whether a specific line within a map location tooltip is currently visible.

## Signature

```lua
IsMapLocationTooltipLineVisible(*luaindex* _locationIndex_, *luaindex* _tooltipLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the map location. |
| tooltipLineIndex | luaindex | The index of the tooltip line to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVisible | bool | True if the line is visible, false otherwise. |

## Example

```lua
local numTooltipLines = GetNumMapLocationTooltipLines(locationIndex)
for lineIndex = 1, numTooltipLines do
    if(IsMapLocationTooltipLineVisible(locationIndex, lineIndex)) then
        --Create labels for the lines. The size of the header depends on the lines.
        local icon, name, groupingId, categoryName = GetMapLocationTooltipLineInfo(locationIndex, lineIndex)
    end
end
