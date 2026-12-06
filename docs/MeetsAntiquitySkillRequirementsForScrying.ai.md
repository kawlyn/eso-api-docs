+++
title = "MeetsAntiquitySkillRequirementsForScrying"
api_version = "101051"
category = "General"
+++

# MeetsAntiquitySkillRequirementsForScrying

Checks if the player meets the skill requirements to scry the antiquity with the specified ID.

## Signature

```lua
MeetsAntiquitySkillRequirementsForScrying(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| meetsSkillRequirements | bool | True if the player meets the requirements, false otherwise. |

## Example

```lua
local meetsRequirements = MeetsAntiquitySkillRequirementsForScrying(antiquityId)
