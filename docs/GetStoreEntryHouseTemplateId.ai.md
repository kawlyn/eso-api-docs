+++
title = "GetStoreEntryHouseTemplateId"
api_version = "101051"
category = "General"
+++

# GetStoreEntryHouseTemplateId

Retrieves the ID of the house template for a specific store entry.

## Signature

```lua
GetStoreEntryHouseTemplateId(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseTemplateId | integer | The ID of the house template. |

## Example

```lua
local houseTemplateId = GetStoreEntryHouseTemplateId(entryIndex)
