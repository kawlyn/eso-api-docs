+++
title = "GetGameCameraPickpocketingBonusInfo"
api_version = "101051"
category = "General"
+++

# GetGameCameraPickpocketingBonusInfo

Returns information about the pickpocketing bonus for the target currently in the game camera view.

## Signature

```lua
GetGameCameraPickpocketingBonusInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inBonus | bool | None |
| isHostile | bool | None |
| percentChance | integer | None |
| difficulty | [PickpocketDifficultyType|#PickpocketDifficultyType] | None |
| isEmpty | bool | None |
| prospectiveResult | [ProspectivePickpocketResult|#ProspectivePickpocketResult] | None |
| monsterSocialClassString | string | None |
| monsterSocialClass | [MonsterSocialClass|#MonsterSocialClass] | None |

## Example

```lua
local isHostile, difficulty, isEmpty, prospectiveResult, monsterSocialClassString, monsterSocialClass
local inBonus, isHostile, percentChance, difficulty, isEmpty, prospectiveResult, monsterSocialClassString, monsterSocialClass = GetGameCameraPickpocketingBonusInfo()
