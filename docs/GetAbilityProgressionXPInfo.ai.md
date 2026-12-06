+++
title = "GetAbilityProgressionXPInfo"
api_version = "101051"
category = "General"
+++

# GetAbilityProgressionXPInfo

Retrieves the experience points and morph status for a specific ability progression index.

## Signature

```lua
GetAbilityProgressionXPInfo(*luaindex* _progressionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionIndex | luaindex | Identifies the ability progression index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lastRankXp | integer | The experience points for the last rank. |
| nextRankXP | integer | The experience points for the next rank. |
| currentXP | integer | The current experience points. |
| atMorph | bool | True if the current rank is a morph. |

## Example

```lua
local progressionIndex = 1
local _, _, _, atMorph = GetAbilityProgressionXPInfo(progressionIndex)

if atMorph then
    d("Morph available")
end
