+++
title = "ShouldHideTooltipRequiredLevel"
api_version = "101051"
category = "General"
+++

# ShouldHideTooltipRequiredLevel

Determines if the required level for an item link should be hidden in a tooltip.

## Signature

```lua
ShouldHideTooltipRequiredLevel(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldHideLevel | bool | True if the required level should be hidden. |

## Example

```lua
local hideItemLevel = ShouldHideTooltipRequiredLevel(itemLink)
