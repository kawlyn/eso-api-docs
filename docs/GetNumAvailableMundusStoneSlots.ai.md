+++
title = "GetNumAvailableMundusStoneSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumAvailableMundusStoneSlots

Returns the number of available Mundus Stone slots for the player.

## Signature

```lua
GetNumAvailableMundusStoneSlots()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMundusStoneSlots | integer | The number of available Mundus Stone slots. |

## Example

```lua
local numMundusSlots = GetNumAvailableMundusStoneSlots()
for i = 1, numMundusSlots do
    -- Logic for each Mundus Stone slot
end
