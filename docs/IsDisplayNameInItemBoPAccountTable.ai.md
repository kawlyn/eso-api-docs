+++
title = "IsDisplayNameInItemBoPAccountTable"
api_version = "101051"
category = "General"
+++

# IsDisplayNameInItemBoPAccountTable

Checks if the specified display name is associated with an item that is Bound on Pickup in the account table.

## Signature

```lua
IsDisplayNameInItemBoPAccountTable(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |
| displayName | string | The display name to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInTable | bool | True if the display name is in the table, false otherwise. |

## Example

```lua
local isInTable = IsDisplayNameInItemBoPAccountTable(bagId, slotIndex, "PlayerName")
