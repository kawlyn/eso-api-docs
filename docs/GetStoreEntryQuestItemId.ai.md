+++
title = "GetStoreEntryQuestItemId"
api_version = "101051"
category = "General"
+++

# GetStoreEntryQuestItemId

Returns the quest item ID associated with a specific store entry index.

## Signature

```lua
GetStoreEntryQuestItemId(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | The quest item ID associated with the store entry. |

## Example

```lua
local questId = GetStoreEntryQuestItemId(entryIndex)
