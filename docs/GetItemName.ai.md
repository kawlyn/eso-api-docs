+++
title = "GetItemName"
api_version = "101051"
category = "General"
+++

# GetItemName

Retrieves the localized name of the item at the specified bag and slot index.

## Signature

```lua
GetItemName(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the item. |

## Example

```lua
local itemName = GetItemName(BAG_BACKPACK, 1)
