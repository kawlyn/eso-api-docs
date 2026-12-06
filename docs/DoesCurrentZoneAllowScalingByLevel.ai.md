+++
title = "DoesCurrentZoneAllowScalingByLevel"
api_version = "101051"
category = "General"
+++

# DoesCurrentZoneAllowScalingByLevel

Checks if the current zone allows scaling based on the player's level.

## Signature

```lua
DoesCurrentZoneAllowScalingByLevel()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allowsScaling | bool | True if the current zone allows scaling by level, false otherwise. |

## Example

```lua
if DoesCurrentZoneAllowScalingByLevel() then
    TriggerTutorial(TUTORIAL_TRIGGER_SCALEABLE_REGION_ENTERED)
end
