+++
title = "GetSmithingPatternInfoForItemSet"
api_version = "101051"
category = "General"
+++

# GetSmithingPatternInfoForItemSet

Returns the pattern index, material index, and resulting item ID for a specific item set pattern based on the provided item template ID, item set ID, material ID, and trait type.

## Signature

```lua
GetSmithingPatternInfoForItemSet(*integer* _itemTemplateId_, *integer* _itemSetId_, *integer* _materialItemId_, *[ItemTraitType|#ItemTraitType]* _traitType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTemplateId | integer | The ID of the item template. |
| itemSetId | integer | The ID of the item set. |
| materialItemId | integer | The ID of the material. |
| traitType | [ItemTraitType|#ItemTraitType] | The type of item trait. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex:nilable | The index of the smithing pattern. |
| materialIndex | luaindex:nilable | The index of the material. |
| resultingItemId | integer:nilable | The ID of the resulting item. |

## Example

```lua
local patternIndex, materialIndex, desiredItemId = GetSmithingPatternInfoForItemSet(conditionInfo.itemTemplateId, conditionInfo.itemSetId, conditionInfo.materialItemId, conditionInfo.itemTraitType)
if patternIndex and materialIndex then
    craftingQuestIndices.patternIndices[patternIndex] = true
    craftingQuestIndices.materialIndex = materialIndex
    craftingQuestIndices.traitId = conditionInfo.itemTraitType
end
