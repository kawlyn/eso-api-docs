+++
title = "PreviewStoreEntryAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# PreviewStoreEntryAction

Applies a specific action to a store entry preview, optionally specifying a variation.

## Signature

```lua
PreviewStoreEntryAction(*luaindex* _entryIndex_, *luaindex* _variation_, *luaindex* _action_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry to preview. |
| variation | luaindex | The index of the variation to preview. |
| action | luaindex | The index of the action to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PreviewStoreEntryAction(1, 0, 0)
