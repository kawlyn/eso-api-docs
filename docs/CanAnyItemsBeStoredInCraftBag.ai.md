+++
title = "CanAnyItemsBeStoredInCraftBag"
api_version = "101051"
category = "General"
+++

# CanAnyItemsBeStoredInCraftBag

Checks if items in the specified bag can be moved to the craft bag.

## Signature

```lua
CanAnyItemsBeStoredInCraftBag(bagId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeStoredInCraftBag | bool | True if items in the bag can be stored in the craft bag, false otherwise. |

## Example

```lua
local canStore = CanAnyItemsBeStoredInCraftBag(BAG_BACKPACK)
