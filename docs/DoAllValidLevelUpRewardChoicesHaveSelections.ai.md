+++
title = "DoAllValidLevelUpRewardChoicesHaveSelections"
api_version = "101051"
category = "General"
+++

# DoAllValidLevelUpRewardChoicesHaveSelections

Checks whether the player has made valid selections for all level-up reward choices.

## Signature

```lua
DoAllValidLevelUpRewardChoicesHaveSelections()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allSelectionsMade | bool | True if all valid level-up reward choices have selections, false otherwise. |

## Example

```lua
local hasMadeAllSelections = DoAllValidLevelUpRewardChoicesHaveSelections()
if not hasMadeAllSelections then
    print("Not all selections made")
end
