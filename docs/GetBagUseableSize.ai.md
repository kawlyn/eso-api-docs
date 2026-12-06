+++
title = "GetBagUseableSize"
api_version = "101051"
category = "General"
+++

# GetBagUseableSize

Returns the number of useable slots in the specified bag.

## Signature

```lua
GetBagUseableSize(*[Bag|#Bag]* _bagId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bagSlots | integer | The number of useable slots in the specified bag. |

## Example

```lua
local size = GetBagUseableSize(BAG_BACKPACK)
