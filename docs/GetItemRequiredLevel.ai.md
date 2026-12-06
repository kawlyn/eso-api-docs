+++
title = "GetItemRequiredLevel"
api_version = "101051"
category = "General"
+++

# GetItemRequiredLevel

Retrieves the minimum level required to equip an item found in a specific bag and slot.

## Signature

```lua
GetItemRequiredLevel(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | None |
| slotIndex | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredLevel | integer | None |

## Example

```lua
local level = GetItemRequiredLevel(0, 0)
