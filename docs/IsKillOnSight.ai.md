+++
title = "IsKillOnSight"
api_version = "101051"
category = "General"
+++

# IsKillOnSight

Returns a boolean value indicating if the player is a Kill on Sight target.

## Signature

```lua
IsKillOnSight()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKillOnSight | bool | A boolean value indicating if the player is a Kill on Sight target. |

## Example

```lua
self.infamyMeterState.isKOS = IsKillOnSight()
