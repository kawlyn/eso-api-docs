+++
title = "IsTraitKnownForItem"
api_version = "101051"
category = "General"
+++

# IsTraitKnownForItem

Checks if a specific item trait is known for a given item.

## Signature

```lua
IsTraitKnownForItem(*integer* _itemId_, *[ItemTraitType|#ItemTraitType]* _traitType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The ID of the item to check. |
| traitType | [ItemTraitType|#ItemTraitType] | The trait type to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKnown | bool | True if the trait is known, false otherwise. |

## Example

```lua
local isKnown = IsTraitKnownForItem(itemId, ITEM_TRAIT_TYPE_HEALTH)
if isKnown then
    print("Trait is known")
end
