+++
title = "GetCursorVengeancePerkData"
api_version = "101051"
category = "General"
+++

# GetCursorVengeancePerkData

Retrieves data about the vengeance perk currently on the cursor.

## Signature

```lua
GetCursorVengeancePerkData()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| vengeancePerkIndex | luaindex:nilable | The index of the vengeance perk on the cursor. |
| vengeancePerkSlotFlag | [VengeancePerkSlotFlags|#VengeancePerkSlotFlags]:nilable | The slot flags for the vengeance perk on the cursor. |

## Example

```lua
local perkIndex, sourceSlot = GetCursorVengeancePerkData()
