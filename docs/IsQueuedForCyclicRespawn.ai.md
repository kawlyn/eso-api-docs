+++
title = "IsQueuedForCyclicRespawn"
api_version = "101051"
category = "General"
+++

# IsQueuedForCyclicRespawn

Checks if the player is queued for cyclic respawn to determine if buttons should be disabled.

## Signature

```lua
IsQueuedForCyclicRespawn()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| queuedForRespawn | bool | True if the player is queued for cyclic respawn. |

## Example

```lua
return IsQueuedForCyclicRespawn() and not IsResurrectPending()
