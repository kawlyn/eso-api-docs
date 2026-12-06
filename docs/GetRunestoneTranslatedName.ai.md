+++
title = "GetRunestoneTranslatedName"
api_version = "101051"
category = "General"
+++

# GetRunestoneTranslatedName

Returns the translated name of the runestone item located at the specified slot in the given bag.

## Signature

```lua
GetRunestoneTranslatedName(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the runestone slot. |
| slotIndex | integer | The slot index of the runestone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string:nilable | The translated name of the runestone, or nil if the slot is empty or invalid. |

## Example

No examples found in call sites.
