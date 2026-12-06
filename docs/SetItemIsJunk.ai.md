+++
title = "SetItemIsJunk"
api_version = "101051"
category = "General"
+++

# SetItemIsJunk

Marks an item in a specific inventory slot as junk or not junk.

## Signature

```lua
SetItemIsJunk(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *bool* _junk_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index of the item. |
| junk | bool | True to mark the item as junk, false to unmark it. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetItemIsJunk(BAG_BACKPACK, 1, true)
