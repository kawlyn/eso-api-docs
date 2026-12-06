+++
title = "GetVengeancePerkTooltipText"
api_version = "101051"
category = "General"
+++

# GetVengeancePerkTooltipText

Returns the tooltip text for a specific vengeance perk definition ID.

## Signature

```lua
GetVengeancePerkTooltipText(*integer* _perkDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkDefId | integer | The definition ID of the vengeance perk. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tooltipText | string | The tooltip text for the vengeance perk. |

## Example

```lua
local text = GetVengeancePerkTooltipText(12345)
