+++
title = "GetLastObjectiveControlEvent"
api_version = "101051"
category = "General"
+++

# GetLastObjectiveControlEvent

Returns the last objective control event type for a specific keep objective and context.

## Signature

```lua
GetLastObjectiveControlEvent(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | keepId |
| objectiveId | integer | objectiveId |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | battlegroundContext |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| controlEvent | [ObjectiveControlEvent|#ObjectiveControlEvent] | controlEvent |

## Example

No examples found in call sites.
