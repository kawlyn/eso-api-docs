+++
title = "GetOverlandDifficulty"
api_version = "101051"
category = "General"
+++

# GetOverlandDifficulty

Returns the current overland difficulty setting of the player.

## Signature

```lua
GetOverlandDifficulty()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| overlandDifficultyType | OverlandDifficultyType | The current overland difficulty setting of the player. |

## Example

```lua
local difficulty = GetOverlandDifficulty()
local difficultyName = GetString("SI_OVERLANDDIFFICULTYTYPE", difficulty)
local difficultyIcon = zo_iconFormat(ZO_CHALLENGE_DIFFICULTY_ICONS_GAMEPAD[difficulty], "135%", "135%")
local difficultyString = zo_strformat(SI_CHALLENGE_DIFFICULTY_DEATH_RECAP_LABEL, difficultyName, difficultyIcon)
print(difficultyString)
