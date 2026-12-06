+++
title = "CanRespawnAtKeep"
api_version = "101051"
category = "General"
+++

# CanRespawnAtKeep

Checks whether a player can respawn at the specified keep.

## Signature

```lua
CanRespawnAtKeep(keepId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canRespawn | bool | True if the player can respawn at the keep, false otherwise. |

## Example

```lua
local keepId = 1
if CanRespawnAtKeep(keepId) then
    print("Respawnable")
end
