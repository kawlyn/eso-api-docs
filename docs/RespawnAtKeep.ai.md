+++
title = "RespawnAtKeep"
api_version = "101051"
category = "General"
+++

# RespawnAtKeep

Respawns the player at the specified keep.

## Signature

```lua
RespawnAtKeep(*integer* _keepId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to respawn at. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local keepId = pin:GetKeepId()
RespawnAtKeep(keepId)
