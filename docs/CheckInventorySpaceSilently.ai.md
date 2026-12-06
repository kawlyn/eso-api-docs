+++
title = "CheckInventorySpaceSilently"
api_version = "101051"
category = "General"
+++

# CheckInventorySpaceSilently

Checks if the player has enough inventory space for a specific number of items without triggering a UI message.

## Signature

```lua
CheckInventorySpaceSilently(*integer* _numItems_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| numItems | integer | The number of inventory slots required. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| haveSpace | bool | `true` if the player has enough space, otherwise `false`. |

## Example

```lua
local requiredSlots = 5
if CheckInventorySpaceSilently(requiredSlots) then
    print("Space available")
end
