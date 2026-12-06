+++
title = "GetNumStoreEntryPreviewActions"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumStoreEntryPreviewActions

Returns the number of preview actions for a specific store entry variation.

## Signature

```lua
GetNumStoreEntryPreviewActions(*luaindex* _entryIndex_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |
| variation | luaindex | The index of the variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | The number of preview actions. |

## Example

```lua
local numActions = GetNumStoreEntryPreviewActions(storeEntryIndex, variationIndex)
for i = 1, numActions do
    local actionName = GetStoreEntryPreviewActionDisplayName(storeEntryIndex, variationIndex, i)
end
