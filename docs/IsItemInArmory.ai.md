+++
title = "IsItemInArmory"
api_version = "101051"
category = "General"
+++

# IsItemInArmory

Checks if the item at the specified bag and slot index is part of an armory build.

## Signature

```lua
IsItemInArmory(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInAnyBuild | bool | True if the item is in an armory build, false otherwise. |

## Example

```lua
local bagId = BAG_BACKPACK
local slotIndex = 1
if IsItemInArmory(bagId, slotIndex) then
    print("Item is in an armory build.")
end
