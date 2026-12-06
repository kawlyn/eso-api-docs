+++
title = "GetNextDirtyUnlockedConsolidatedSmithingItemSetId"
api_version = "101051"
category = "General"
+++

# GetNextDirtyUnlockedConsolidatedSmithingItemSetId

Returns the next item set ID that is dirty and unlocked, starting from the specified ID.

## Signature

```lua
GetNextDirtyUnlockedConsolidatedSmithingItemSetId(*integer:nilable* _lastItemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastItemSetId | integer:nilable | The previous item set ID to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextItemSetId | integer:nilable | The next item set ID that is dirty and unlocked. |

## Example

```lua
local function GetNextDirtyUnlockedSetIdIter(_, previousSetId)
    return GetNextDirtyUnlockedConsolidatedSmithingItemSetId(previousSetId)
end
