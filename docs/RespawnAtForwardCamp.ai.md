+++
title = "RespawnAtForwardCamp"
api_version = "101051"
category = "General"
+++

# RespawnAtForwardCamp

Respawns the player at the forward camp specified by the provided index.

## Signature

```lua
RespawnAtForwardCamp(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the forward camp. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RespawnAtForwardCamp(pin:GetForwardCampIndex())
