+++
title = "GetNextVirtualBagSlotId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNextVirtualBagSlotId

Returns the next slot ID in the virtual bag sequence after the specified slot ID.

## Signature

```lua
GetNextVirtualBagSlotId(*integer:nilable* _lastSlotId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastSlotId | integer:nilable | The slot ID to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextSlotId | integer:nilable | The next slot ID in the virtual bag sequence, or nil if no next slot exists. |

## Example

```lua
local nextSlot = GetNextVirtualBagSlotId(lastSlotId)
