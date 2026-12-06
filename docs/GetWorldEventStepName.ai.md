+++
title = "GetWorldEventStepName"
api_version = "101051"
category = "General"
+++

# GetWorldEventStepName

Returns the localized name of a specific step within a world event instance.

## Signature

```lua
GetWorldEventStepName(*integer* _worldEventInstanceId_, *integer* _stepDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The unique identifier for the world event instance. |
| stepDefId | integer | The unique identifier for the event step definition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the world event step. |

## Example

```lua
local stepName = GetWorldEventStepName(worldEventInstanceId, stepDefId)
