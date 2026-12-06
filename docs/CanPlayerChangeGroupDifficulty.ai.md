+++
title = "CanPlayerChangeGroupDifficulty"
api_version = "101051"
category = "Group & Instance"
+++

# CanPlayerChangeGroupDifficulty

Determines whether the player is allowed to change the group difficulty and returns the reason if they are not.

## Signature

```lua
CanPlayerChangeGroupDifficulty()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canChange | bool | Indicates if the player can change the group difficulty. |
| reason | [GroupDifficultyChangeReason|#GroupDifficultyChangeReason] | The reason why the player cannot change difficulty. |

## Example

```lua
local canChange, reason = CanPlayerChangeGroupDifficulty()
if canChange then
    -- Logic to change difficulty
end
