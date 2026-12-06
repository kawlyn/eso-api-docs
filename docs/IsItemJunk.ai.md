+++
title = "IsItemJunk"
api_version = "101051"
category = "General"
+++

# IsItemJunk

Checks whether the item at the specified slot is junk.

## Signature

```lua
IsItemJunk([Bag|#Bag] bagId, integer slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| junk | bool | `true` if the item is junk, `false` otherwise. |

## Example

```lua
local isJunk = IsItemJunk(BAG_BACKPACK, 0)
