+++
title = "GetNumItemSetCollectionSlotsUnlocked"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumItemSetCollectionSlotsUnlocked

Returns the number of unlocked slots for the specified item set.

## Signature

```lua
GetNumItemSetCollectionSlotsUnlocked(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSlotsUnlocked | integer | The number of unlocked slots for the item set. |

## Example

```lua
local unlockedCount = GetNumItemSetCollectionSlotsUnlocked(12345)
