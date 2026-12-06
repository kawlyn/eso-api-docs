+++
title = "GetStoreEntryPreviewActionDisplayName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetStoreEntryPreviewActionDisplayName

Returns the display name of a specific preview action for a store entry and variation.

## Signature

```lua
GetStoreEntryPreviewActionDisplayName(luaindex entryIndex, luaindex variation, luaindex action)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |
| variation | luaindex | The index of the item variation. |
| action | luaindex | The index of the preview action. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionDisplayName | string | The display name of the preview action. |

## Example

```lua
local previewActionDisplayName = GetStoreEntryPreviewActionDisplayName(1, 0, 0)
