+++
title = "GetOverlandDifficultyDescription"
api_version = "101051"
category = "General"
+++

# GetOverlandDifficultyDescription

Returns the description string for a specified overland difficulty type.

## Signature

```lua
GetOverlandDifficultyDescription(*[OverlandDifficultyType|#OverlandDifficultyType]* _overlandDifficultyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| overlandDifficultyType | OverlandDifficultyType | The overland difficulty type to get the description for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| overlandDifficultyDescription | string | The description string for the specified difficulty type. |

## Example

```lua
local difficultyType = OVERLAND_DIFFICULTY_NORMAL
local description = GetOverlandDifficultyDescription(difficultyType)
print(description)
