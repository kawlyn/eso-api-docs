+++
title = "GetTributeMechanicSetbackTypeForPlayer"
api_version = "101051"
category = "General"
+++

# GetTributeMechanicSetbackTypeForPlayer

Returns the setback type for a specific tribute mechanic and player perspective.

## Signature

```lua
GetTributeMechanicSetbackTypeForPlayer(*[TributeMechanic|#TributeMechanic]* _mechanicType_, *[TributePlayerPerspective|#TributePlayerPerspective]* _targetPlayer_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicType | [TributeMechanic] | The tribute mechanic type. |
| targetPlayer | [TributePlayerPerspective] | The player perspective to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicSetbackType | [TributeMechanicSetbackType] | The setback type for the mechanic and player. |

## Example

```lua
local isNegative = GetTributeMechanicSetbackTypeForPlayer(TRIBUTE_MECHANIC_BLOOD_MOON, PLAYER_CONTEXT_SELF) ~= TRIBUTE_MECHANIC_SETBACK_TYPE_NONE
