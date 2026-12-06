+++
title = "GetVengeancePerkTooltipTextAtIndex"
api_version = "101051"
category = "General"
+++

# GetVengeancePerkTooltipTextAtIndex

Returns the tooltip text for a vengeance perk at the specified index.

## Signature

```lua
GetVengeancePerkTooltipTextAtIndex(luaindex perkIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkIndex | luaindex | The index of the vengeance perk. |
| roleIndex | luaindex:nilable | The index of the role. If nil, the default role is used. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tooltipText | string | The tooltip text for the perk. |

## Example

```lua
local text = GetVengeancePerkTooltipTextAtIndex(perkIndex)
