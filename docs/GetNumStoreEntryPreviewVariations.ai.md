+++
title = "GetNumStoreEntryPreviewVariations"
api_version = "101051"
category = "General"
+++

# GetNumStoreEntryPreviewVariations

Returns the number of preview variations available for a store entry.

## Signature

```lua
GetNumStoreEntryPreviewVariations(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | The number of preview variations. |

## Example

```lua
local numVariations = GetNumStoreEntryPreviewVariations(storeEntryIndex)
