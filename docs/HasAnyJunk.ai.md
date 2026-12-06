+++
title = "HasAnyJunk"
api_version = "101051"
category = "General"
+++

# HasAnyJunk

Checks if the specified inventory bag contains junk items, optionally excluding stolen items.

## Signature

```lua
HasAnyJunk(bagId, excludeStolenItems)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the inventory bag to check. |
| excludeStolenItems | bool | If true, stolen items are not counted as junk. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasJunk | bool | True if the bag contains junk items, false otherwise. |

## Example

```lua
return HasAnyJunk(BAG_BACKPACK, DONT_COUNT_STOLEN_ITEMS)
