+++
title = "IsAlchemyItemTraitKnown"
api_version = "101051"
category = "General"
+++

# IsAlchemyItemTraitKnown

Checks whether a specific alchemy trait is known for a given reagent slot.

## Signature

```lua
IsAlchemyItemTraitKnown(*[Bag|#Bag]* _reagentBagId_, *integer* _reagentSlotIndex_, *luaindex* _traitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| reagentBagId | [Bag|#Bag] | The bag containing the reagent. |
| reagentSlotIndex | integer | The slot index of the reagent. |
| traitIndex | luaindex | The index of the alchemy trait to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKnown | bool | True if the trait is known, false otherwise. |

## Example

```lua
local bagId, slotIndex = 0, 1
local traitIndex = 1
if IsAlchemyItemTraitKnown(bagId, slotIndex, traitIndex) then
    print("Trait is known")
end
