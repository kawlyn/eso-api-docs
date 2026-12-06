+++
title = "DoesCurrentZoneAllowBattleLevelScaling"
api_version = "101051"
category = "General"
+++

# DoesCurrentZoneAllowBattleLevelScaling

Checks if the current zone allows scaling player power based on battle levels.

## Signature

```lua
DoesCurrentZoneAllowBattleLevelScaling()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allowsBattleLevelScaling | bool | Indicates whether the current zone allows battle level scaling. |

## Example

```lua
if DoesCurrentZoneAllowBattleLevelScaling() then
    print("Battle level scaling is active in this zone.")
end
