+++
title = "GetMundusWarningLevel"
api_version = "101051"
category = "General"
+++

# GetMundusWarningLevel

Returns the level threshold at which a player is considered to be at the Mundus Stone warning level.

## Signature

```lua
GetMundusWarningLevel()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| warningLevel | integer | The level threshold for the Mundus Stone warning level. |

## Example

```lua
local playerLevel = GetUnitLevel("player")
local warningLevel = GetMundusWarningLevel()
local isPlayerAtMundusWarningLevel = playerLevel >= warningLevel
