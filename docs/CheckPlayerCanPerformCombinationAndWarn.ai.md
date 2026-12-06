+++
title = "CheckPlayerCanPerformCombinationAndWarn"
api_version = "101051"
category = "General"
+++

# CheckPlayerCanPerformCombinationAndWarn

Checks if the player can perform a combination action and warns them if they cannot.

## Signature

```lua
CheckPlayerCanPerformCombinationAndWarn(*integer* _combinationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationId | integer | The ID of the combination to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canPerformCombination | bool | `true` if the player can perform the combination, `false` otherwise. |

## Example

```lua
if not CheckPlayerCanPerformCombinationAndWarn(self.referenceId) then
    return
end
