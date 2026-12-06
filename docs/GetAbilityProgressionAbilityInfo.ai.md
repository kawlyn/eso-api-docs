+++
title = "GetAbilityProgressionAbilityInfo"
api_version = "101051"
category = "General"
+++

# GetAbilityProgressionAbilityInfo

Retrieves the name, texture, and ability index for a specific ability progression at a given rank and morph state.

## Signature

```lua
GetAbilityProgressionAbilityInfo(luaindex progressionIndex, integer morph, integer rank)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionIndex | luaindex | The index of the ability progression. |
| morph | integer | The morph state of the ability. |
| rank | integer | The rank of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the ability. |
| texture | string | The texture path for the ability. |
| abilityIndex | luaindex | The index of the ability. |

## Example

```lua
local name, texture, abilityIndex = GetAbilityProgressionAbilityInfo(progressionIndex, morph, rank)
