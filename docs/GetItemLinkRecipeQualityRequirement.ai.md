+++
title = "GetItemLinkRecipeQualityRequirement"
api_version = "101051"
category = "General"
+++

# GetItemLinkRecipeQualityRequirement

Returns the required quality level for a recipe item link.

## Signature

```lua
GetItemLinkRecipeQualityRequirement(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string of the recipe. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| qualityRequirement | integer | The required quality level for the recipe. |

## Example

```lua
local requiredQuality = GetItemLinkRecipeQualityRequirement(itemLink)
if requiredQuality > 0 then
    local quality = GetNonCombatBonus(NON_COMBAT_BONUS_PROVISIONING_RARITY_LEVEL)
    if quality >= requiredQuality then
    end
end
