+++
title = "SetPlayerConfirmedEndlessDungeonCompanionSummoning"
api_version = "101051"
category = "General"
+++

# SetPlayerConfirmedEndlessDungeonCompanionSummoning

Sets a flag indicating that the player has confirmed the summoning of a companion for the current Endless Dungeon instance.

## Signature

```lua
SetPlayerConfirmedEndlessDungeonCompanionSummoning(*bool* _confirmed_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| confirmed | bool | Indicates whether the player has confirmed the companion summoning for the current Endless Dungeon instance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetPlayerConfirmedEndlessDungeonCompanionSummoning(true)
