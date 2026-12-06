+++
title = "IsConsolidatedSmithingItemSetIdUnlocked"
api_version = "101051"
category = "General"
+++

# IsConsolidatedSmithingItemSetIdUnlocked

Checks if a Smithing item set is unlocked.

## Signature

```lua
IsConsolidatedSmithingItemSetIdUnlocked(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the Smithing item set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the item set is unlocked, false otherwise. |

## Example

```lua
if IsConsolidatedSmithingItemSetIdUnlocked(conditionInfo.itemSetId) then
