+++
title = "CanItemBeUsedToLearn"
api_version = "101051"
category = "General"
+++

# CanItemBeUsedToLearn

Checks if an item in a specific slot can be used to learn a skill or trait.

## Signature

```lua
CanItemBeUsedToLearn([Bag|#Bag] bagId, integer slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeUsedToLearn | bool | True if the item can be used to learn, false otherwise. |

## Example

```lua
local canBeUsedToLearn = CanItemBeUsedToLearn(BAG_BACKPACK, 1)
