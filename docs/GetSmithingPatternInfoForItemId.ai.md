+++
title = "GetSmithingPatternInfoForItemId"
api_version = "101051"
category = "General"
+++

# GetSmithingPatternInfoForItemId

Retrieves the pattern index and material index for a specific smithing item, material, and crafting type.

## Signature

```lua
GetSmithingPatternInfoForItemId(*integer* _itemId_, *integer* _materialItemId_, *[TradeskillType|#TradeskillType]* _craftingSkillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The ID of the smithing item. |
| materialItemId | integer | The ID of the material item. |
| craftingSkillType | [TradeskillType|#TradeskillType] | The type of crafting skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex:nilable | The index of the smithing pattern. |
| materialIndex | luaindex:nilable | The index of the material. |

## Example

```lua
local patternIndex, materialIndex = GetSmithingPatternInfoForItemId(itemId, materialItemId, craftingType)
