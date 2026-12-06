+++
title = "GetUnitBuffInfo"
api_version = "101051"
category = "General"
+++

# GetUnitBuffInfo

Returns detailed information about a buff or debuff on the specified unit.

## Signature

```lua
GetUnitBuffInfo(string unitTag, luaindex buffIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The tag of the unit to query. |
| buffIndex | luaindex | The index of the buff or debuff to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| buffName | string | The name of the buff or debuff. |
| timeStarted | number | The time in seconds when the buff or debuff started. |
| timeEnding | number | The time in seconds when the buff or debuff ends. |
| buffSlot | integer | The slot index of the buff or debuff. |
| stackCount | integer | The number of stacks of the buff or debuff. |
| iconFilename | textureName | The filename of the icon for the buff or debuff. |
| deprecatedBuffType | string | The deprecated type of the buff or debuff. |
| effectType | [BuffEffectType|#BuffEffectType] | The type of effect the buff or debuff provides. |
| abilityType | [AbilityType|#AbilityType] | The type of ability associated with the buff or debuff. |
| statusEffectType | [StatusEffectType|#StatusEffectType] | The type of status effect associated with the buff or debuff. |
| abilityId | integer | The ID of the ability associated with the buff or debuff. |
| canClickOff | bool | Whether the buff or debuff can be clicked off. |
| castByPlayer | bool | Whether the buff or debuff was cast by the player. |

## Example

```lua
local unitTag = "player"
local buffIndex = 1
local buffName, timeStarted, timeEnding, buffSlot, stackCount, iconFilename, deprecatedBuffType, effectType, abilityType, statusEffectType, abilityId, canClickOff, castByPlayer = GetUnitBuffInfo(unitTag, buffIndex)
