+++
title = "GetItemActorCategory"
api_version = "101051"
category = "General"
+++

# GetItemActorCategory

Returns the category of an item based on its usage, such as player or companion.

## Signature

```lua
GetItemActorCategory(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the item. |

## Example

```lua
local category = GetItemActorCategory(BAG_BACKPACK, 1)
