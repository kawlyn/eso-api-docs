+++
title = "GetStoreEntryStatValue"
api_version = "101051"
category = "General"
+++

# GetStoreEntryStatValue

Retrieves the stat value for a specific store entry index.

## Signature

```lua
GetStoreEntryStatValue(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| statValue | integer | The stat value of the store entry. |

## Example

```lua
local statValue = GetStoreEntryStatValue(entryIndex)
