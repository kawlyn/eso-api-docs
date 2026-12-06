+++
title = "IsAlchemySolventForItemAndMaterialId"
api_version = "101051"
category = "General"
+++

# IsAlchemySolventForItemAndMaterialId

Checks if the item at the specified bag slot is a valid solvent for the given potion item and material.

## Signature

```lua
IsAlchemySolventForItemAndMaterialId(*[Bag|#Bag]* _solventBagId_, *integer* _solventSlotIndex_, *integer* _targetItemId_, *integer* _targetMaterialItemId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | The bag containing the solvent item. |
| solventSlotIndex | integer | The slot index of the solvent item within the bag. |
| targetItemId | integer | The ID of the target potion item. |
| targetMaterialItemId | integer | The ID of the target material. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCorrectSolvent | bool | True if the item is a valid solvent for the target item and material; otherwise, false. |

## Example

```lua
if IsAlchemySolventForItemAndMaterialId(data.bag, data.index, alchemyQuestInfo.basePotionItemId, alchemyQuestInfo.materialItemId) then
    -- Logic to add the item to the list of potential solvents
end
