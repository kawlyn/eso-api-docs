+++
title = "RequestChangePlayerOverlandDifficulty"
api_version = "101051"
category = "General"
+++

# RequestChangePlayerOverlandDifficulty

Requests a change to the player's overland difficulty level to the specified type.

## Signature

```lua
RequestChangePlayerOverlandDifficulty(*[OverlandDifficultyType|#OverlandDifficultyType]* _overlandDifficultyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| overlandDifficultyType | OverlandDifficultyType | The difficulty type to set for the player's overland zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestChangePlayerOverlandDifficulty(OverlandDifficultyType_Challenging)
