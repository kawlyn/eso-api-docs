+++
title = "GetLootAntiquityLeadId"
api_version = "101051"
category = "General"
+++

# GetLootAntiquityLeadId

Returns the antiquity ID associated with the specified loot ID.

## Signature

```lua
GetLootAntiquityLeadId(*integer* _lootId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lootId | integer | The loot ID to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The antiquity ID associated with the loot ID. |

## Example

```lua
local antiquityId = GetLootAntiquityLeadId(selectedData.lootId)
