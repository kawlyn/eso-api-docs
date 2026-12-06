+++
title = "IsUnitChampionBattleLeveled"
api_version = "101051"
category = "General"
+++

# IsUnitChampionBattleLeveled

Checks whether the specified unit is currently in a zone where champion points are battle-leveled.

## Signature

```lua
IsUnitChampionBattleLeveled(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isChampBattleLeveled | bool | True if the unit is champion battle leveled, false otherwise. |

## Example

```lua
if IsUnitChampionBattleLeveled("player") then
    TriggerTutorial(TUTORIAL_TRIGGER_BATTLE_LEVEL_ZONE_ENTERED_VETERAN)
end
