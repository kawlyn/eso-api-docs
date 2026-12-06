+++
title = "GetItemCompanionType"
api_version = "101051"
category = "General"
+++

# GetItemCompanionType

Retrieves the companion type of an item in a specific bag and slot.

## Signature

```lua
GetItemCompanionType(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | None |
| slotIndex | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| companionType | [CompanionType|#CompanionType] | None |

## Example

```lua
slot.companionType = GetItemCompanionType(bagId, slotIndex)
