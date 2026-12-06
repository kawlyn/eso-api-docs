+++
title = "GetOverlandDifficultyEffects"
api_version = "101051"
category = "General"
+++

# GetOverlandDifficultyEffects

Returns a localized string describing the effects of the specified overland difficulty type.

## Signature

```lua
GetOverlandDifficultyEffects(*[OverlandDifficultyType|#OverlandDifficultyType]* _overlandDifficultyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| overlandDifficultyType | OverlandDifficultyType | The overland difficulty type to query effects for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| overlandDifficultyEffects | string | A localized string describing the effects of the specified difficulty. |

## Example

```lua
local difficulty = OVERLAND_DIFFICULTY_TYPE_NORMAL
local difficultyEffects = GetOverlandDifficultyEffects(difficulty)
print(difficultyEffects)
