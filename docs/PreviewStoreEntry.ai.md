+++
title = "PreviewStoreEntry"
api_version = "101051"
category = "General"
+++

# PreviewStoreEntry

Displays a preview of a store entry in the item preview system.

## Signature

```lua
PreviewStoreEntry(*luaindex* _entryIndex_, *luaindex* _variation_, *integer* _dyeBrushId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry to preview. |
| variation | luaindex | The variation index of the item. |
| dyeBrushId | integer | The ID of the dye brush to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PreviewStoreEntry(self.storeEntryIndex, variationIndex)
