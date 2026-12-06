+++
title = "GetSmithingImprovedItemLink"
api_version = "101051"
category = "General"
+++

# GetSmithingImprovedItemLink

Returns the item link for a smithing improvement result.

## Signature

```lua
GetSmithingImprovedItemLink(*[Bag|#Bag]* _itemToImproveBagId_, *integer* _itemToImproveSlotIndex_, *[TradeskillType|#TradeskillType]* _craftingSkillType_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToImproveBagId | [Bag] | Bag ID of the item to improve. |
| itemToImproveSlotIndex | integer | Slot index of the item to improve. |
| craftingSkillType | [TradeskillType] | The crafting skill type. |
| linkStyle | [LinkStyle] | The style of the link to generate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local itemLink = GetSmithingImprovedItemLink(itemToImproveBagId, itemToImproveSlotIndex, craftingSkillType)
