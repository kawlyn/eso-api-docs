+++
title = "CanJumpToPlayerInZone"
api_version = "101051"
category = "Group & Instance"
+++

# CanJumpToPlayerInZone

Checks whether the player can jump to another player in the specified zone.

## Signature

```lua
CanJumpToPlayerInZone(zoneId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone identifier to check jump availability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canJump | bool | True if a jump to the zone is possible. |
| result | [JumpToPlayerResult|#JumpToPlayerResult] | The result code indicating why a jump is not possible, if applicable. |

## Example

No examples found in call sites.
