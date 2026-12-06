+++
title = "GetStoreEntryPreviewVariationDisplayName"
api_version = "101051"
category = "General"
+++

# GetStoreEntryPreviewVariationDisplayName

Returns the display name of a specific preview variation for a store entry.

## Signature

```lua
GetStoreEntryPreviewVariationDisplayName(luaindex entryIndex, luaindex variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |
| variation | luaindex | The index of the preview variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| variationDisplayName | string | The display name of the preview variation. |

## Example

```lua
local variationName = GetStoreEntryPreviewVariationDisplayName(storeEntryIndex, variationIndex)
