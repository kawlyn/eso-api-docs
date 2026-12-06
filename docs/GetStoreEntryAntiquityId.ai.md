+++
title = "GetStoreEntryAntiquityId"
api_version = "101051"
category = "General"
+++

# GetStoreEntryAntiquityId

Returns the antiquity ID for a specific store entry index.

## Signature

```lua
GetStoreEntryAntiquityId(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The antiquity ID. |

## Example

```lua
local antiquityId = GetStoreEntryAntiquityId(itemData.slotIndex)
