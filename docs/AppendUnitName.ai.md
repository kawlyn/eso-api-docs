+++
title = "AppendUnitName"
api_version = "101051"
category = "General"
+++

# AppendUnitName

Appends the name of a unit to a tooltip.

## Signature

```lua
AppendUnitName(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit whose name should be appended. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = ZO_WorldMap_GetTooltipForMode(ZO_MAP_TOOLTIP_MODE.INFORMATION)
tooltip:AppendUnitName("player")
