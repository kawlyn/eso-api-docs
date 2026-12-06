+++
title = "GetBagSize"
api_version = "101051"
category = "General"
+++

# GetBagSize

Returns the total number of slots in the specified bag.

## Signature

```lua
GetBagSize(*[Bag|#Bag]* _bagId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bagSlots | integer | The total number of slots in the bag. |

## Example

```lua
local bagSize = GetBagSize(BAG_BACKPACK)
print("Backpack size: " .. bagSize)
