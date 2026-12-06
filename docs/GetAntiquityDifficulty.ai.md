+++
title = "GetAntiquityDifficulty"
api_version = "101051"
category = "General"
+++

# GetAntiquityDifficulty

Retrieves the difficulty level of an antiquity based on its ID.

## Signature

```lua
GetAntiquityDifficulty(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The unique identifier of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| difficulty | AntiquityDifficulty | The difficulty level of the antiquity. |

## Example

```lua
local difficulty = GetAntiquityDifficulty(antiquityId)
