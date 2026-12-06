+++
title = "IsAlchemySolvent"
api_version = "101051"
category = "General"
+++

# IsAlchemySolvent

Checks if the provided item type is a solvent used in Alchemy crafting.

## Signature

```lua
IsAlchemySolvent(*[ItemType|#ItemType]* _itemType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemType | [ItemType|#ItemType] | The item type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAlchemySolvent | bool | Returns true if the item type is a solvent, false otherwise. |

## Example

```lua
local itemType = ITEMTYPE_REAGENT
if IsAlchemySolvent(itemType) then
    print("Item is a solvent")
end
