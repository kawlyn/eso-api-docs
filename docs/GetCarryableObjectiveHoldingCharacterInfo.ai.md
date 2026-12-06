+++
title = "GetCarryableObjectiveHoldingCharacterInfo"
api_version = "101051"
category = "General"
+++

# GetCarryableObjectiveHoldingCharacterInfo

Returns character information for the player holding a specific carryable objective.

## Signature

```lua
GetCarryableObjectiveHoldingCharacterInfo(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rawCharacterName | string | The raw character name string. |
| displayName | string | The display name string. |
| classId | integer | The ID of the character's class. |

## Example

No examples found in call sites.
