+++
title = "GetStoreEntryTypeInfo"
api_version = "101051"
category = "General"
+++

# GetStoreEntryTypeInfo

Returns the item filter type for a specific store entry index.

## Signature

```lua
GetStoreEntryTypeInfo(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemFilterType | [ItemFilterType|#ItemFilterType] | The item filter type for the store entry. |

## Example

```lua
local filterType = GetStoreEntryTypeInfo(1)
