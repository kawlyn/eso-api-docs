+++
title = "GetCompanionAbilityId"
api_version = "101051"
category = "General"
+++

# GetCompanionAbilityId

Returns the ability ID for a companion skill line and ability index.

## Signature

```lua
GetCompanionAbilityId(*integer* _skillLineId_, *luaindex* _abilityIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | ID of the companion skill line. |
| abilityIndex | luaindex | Index of the ability within the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | ID of the companion ability. |

## Example

```lua
local abilityId = GetCompanionAbilityId(skillLineId, abilityIndex)
