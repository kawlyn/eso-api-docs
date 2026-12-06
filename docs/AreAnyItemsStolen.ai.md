+++
title = "AreAnyItemsStolen"
api_version = "101051"
category = "General"
+++

# AreAnyItemsStolen

Returns whether any items in the specified bag are stolen.

## Signature

```lua
AreAnyItemsStolen(bagId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The inventory bag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| anyItemsStolen | bool | True if any items in the bag are stolen, false otherwise. |

## Example

```lua
if AreAnyItemsStolen(INVENTORY_BACKPACK) then
    d("Stolen items detected in backpack!")
end
