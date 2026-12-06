+++
title = "IsCarryableObjectiveCarriedByLocalPlayer"
api_version = "101051"
category = "General"
+++

# IsCarryableObjectiveCarriedByLocalPlayer

Checks if a specific objective is currently held by the local player.

## Signature

```lua
IsCarryableObjectiveCarriedByLocalPlayer(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | Identifies the keep. |
| objectiveId | integer | Identifies the objective. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | Specifies the context type for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCarried | bool | Returns true if the objective is carried by the local player. |

## Example

No examples found in call sites.
