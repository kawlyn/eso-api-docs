+++
title = "GetNextItemSetCollectionId"
api_version = "101051"
category = "General"
+++

# GetNextItemSetCollectionId

Returns the ID of the next item set in the collection list, given the ID of the last item set.

## Signature

```lua
GetNextItemSetCollectionId(*integer:nilable* _lastItemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastItemSetId | integer:nilable | The ID of the last item set to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextItemSetId | integer:nilable | The ID of the next item set in the collection. |

## Example

```lua
local nextItemSetId = GetNextItemSetCollectionId(lastItemSetId)
