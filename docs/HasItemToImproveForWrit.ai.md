+++
title = "HasItemToImproveForWrit"
api_version = "101051"
category = "General"
+++

# HasItemToImproveForWrit

Checks if the player possesses an item to improve a writ based on the specified item ID, material, trait, style, and quality.

## Signature

```lua
HasItemToImproveForWrit(itemId, materialItemId, itemTraitType, itemStyleId, targetFunctionalQuality)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The ID of the item to check. |
| materialItemId | integer | The ID of the material required. |
| itemTraitType | [ItemTraitType|#ItemTraitType] | The trait type required. |
| itemStyleId | integer | The ID of the item style required. |
| targetFunctionalQuality | [ItemQuality|#ItemQuality] | The target functional quality required. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasItem | bool | True if the player has the item to improve the writ; otherwise, false. |

## Example

```lua
craftingQuestIndices.hasItemToImproveForWrit = HasItemToImproveForWrit(desiredItemId, conditionInfo.materialItemId, conditionInfo.itemTraitType, conditionInfo.itemStyleId, conditionInfo.itemFunctionalQuality)
