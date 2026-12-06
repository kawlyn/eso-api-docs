+++
title = "GetItemEnchantSuppressionInfo"
api_version = "101051"
category = "General"
+++

# GetItemEnchantSuppressionInfo

Returns information regarding the suppression status of an item's enchantment and the associated suppression type.

## Signature

```lua
GetItemEnchantSuppressionInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| suppressionType | ItemBonusSuppressionType | The type of enchantment suppression, or `ITEM_BONUS_SUPPRESSION_TYPE_NONE` if the enchantment is not suppressed. |
| refId | integer | The reference ID associated with the suppression type. |

## Example

```lua
local itemBonusSuppressionType, itemBonusSuppressionRefId = GetItemEnchantSuppressionInfo()
if itemBonusSuppressionType ~= ITEM_BONUS_SUPPRESSION_TYPE_NONE then
    -- Handle suppressed enchantment
end
