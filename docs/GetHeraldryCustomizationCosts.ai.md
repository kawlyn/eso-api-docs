+++
title = "GetHeraldryCustomizationCosts"
api_version = "101051"
category = "General"
+++

# GetHeraldryCustomizationCosts

Returns the gold costs for customizing the heraldry background style and colors, and the crest style and color.

## Signature

```lua
GetHeraldryCustomizationCosts()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundStyleCost | integer | The gold cost to change the background style. |
| backgroundPrimaryColorCost | integer | The gold cost to change the primary background color. |
| backgroundSecondaryColorCost | integer | The gold cost to change the secondary background color. |
| crestStyleCost | integer | The gold cost to change the crest style. |
| crestColorCost | integer | The gold cost to change the crest color. |

## Example

```lua
local bgStyleCost, bgPrimaryColorCost, bgSecondaryColorCost, crestStyleCost, crestColorCost = GetHeraldryCustomizationCosts()
