+++
title = "GetMapLocationTooltipLineInfo"
api_version = "101051"
category = "General"
+++

# GetMapLocationTooltipLineInfo

Retrieves information for a specific line in a map location tooltip, including the icon, name, grouping ID, and category name.

## Signature

```lua
GetMapLocationTooltipLineInfo(*luaindex* _locationIndex_, *luaindex* _tooltipLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the map location. |
| tooltipLineIndex | luaindex | The index of the tooltip line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name for the line icon. |
| name | string | The name of the line. |
| grouping | integer | The grouping ID for the line. |
| categoryName | string | The name of the category. |

## Example

```lua
local icon, name, grouping, categoryName = GetMapLocationTooltipLineInfo(locationIndex, lineIndex)
