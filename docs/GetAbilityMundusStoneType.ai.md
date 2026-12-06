+++
title = "GetAbilityMundusStoneType"
api_version = "101051"
category = "General"
+++

# GetAbilityMundusStoneType

Returns the type of Mundus Stone associated with the specified ability ID.

## Signature

```lua
GetAbilityMundusStoneType(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mundusStoneType | MundusStone | The type of Mundus Stone associated with the ability. |

## Example

```lua
local abilityId = 12345
local mundusStoneIndex = GetAbilityMundusStoneType(abilityId)
local iconTexture = ZO_STAT_MUNDUS_ICONS[mundusStoneIndex]
