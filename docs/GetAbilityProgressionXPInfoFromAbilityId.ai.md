+++
title = "GetAbilityProgressionXPInfoFromAbilityId"
api_version = "101051"
category = "General"
+++

# GetAbilityProgressionXPInfoFromAbilityId

Returns information about the experience points required for the next rank of an ability.

## Signature

```lua
GetAbilityProgressionXPInfoFromAbilityId(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasProgression | bool | True if the ability has an associated progression. |
| progressionIndex | luaindex | The index of the progression. |
| lastRankXp | integer | The experience points required for the last rank. |
| nextRankXP | integer | The experience points required for the next rank. |
| currentXP | integer | The current experience points. |
| atMorph | bool | True if the ability is at a morph rank. |

## Example

No examples found in call sites.
