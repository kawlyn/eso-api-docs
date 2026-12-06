+++
title = "GetItemLinkEnchantingRuneClassification"
api_version = "101051"
category = "General"
+++

# GetItemLinkEnchantingRuneClassification

Returns the classification of the enchanting rune contained in the provided item link.

## Signature

```lua
GetItemLinkEnchantingRuneClassification(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| runeClassification | EnchantingRuneClassification | The classification of the enchanting rune. |

## Example

```lua
local runeClassification = GetItemLinkEnchantingRuneClassification(itemLink)
if runeClassification == ENCHANTING_RUNE_POTENCY then
    -- Handle Potency rune logic
end
