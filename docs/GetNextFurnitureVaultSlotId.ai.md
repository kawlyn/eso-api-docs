+++
title = "GetNextFurnitureVaultSlotId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNextFurnitureVaultSlotId

Returns the next furniture vault slot ID after the specified slot ID.

## Signature

```lua
GetNextFurnitureVaultSlotId(*integer:nilable* _lastSlotId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastSlotId | integer:nilable | The slot ID to find the next slot after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextSlotId | integer:nilable | The next furniture vault slot ID. |

## Example

```lua
local nextId = GetNextFurnitureVaultSlotId(currentSlotId)
